#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 L3R, Inc.
"""Check an L3R data file against its signature (<file>.sig.json) and L3R's published signing keys.

    python3 l3r_verify.py FILE SIG.json [--keys-file PATH | --keys-url URL] [--kid KID ...] [--name KEY]
    python3 l3r_verify.py FILE SIG.json --log [LOG_URL]          also check the file is in the public log
    python3 l3r_verify.py FILE SIG.json --log-proof PROOF.json   the same, with an inclusion proof you saved
    python3 l3r_verify.py --answer ANSWER.json [--at ISO_TIME] [--keys-file PATH] [--kid KID ...]
    python3 l3r_verify.py --consistency OLD_HEAD.json [NEW_HEAD.json] [--log LOG_URL] [--proof PROOF.json]
    add --offline to refuse every network fetch (then give --keys-file and saved proofs)

Needs Python 3.9+ and `cryptography` 48 or newer (scripts/requirements-verify.txt pins it with hashes); nothing else.

Local files and network fetches never mix: FILE, SIG, --answer, --keys-file, --log-proof, --consistency and --proof
are always read from disk; --keys-url and --log are always fetched. A fetch goes over https only, to an allowed host
(mcp.l3r.io and l3r.io; --allow-host adds one), every redirect is checked against the same list, and a response is
capped at --max-bytes (5 MB) with a timeout.

A signature file holds a statement (the file's key, SHA-256, SHA3-256, size in bytes, when it was written, the suite
and the signer key ids) and one signature per algorithm over the statement's canonical JSON (sorted keys, no spaces,
UTF-8). The keys document (https://mcp.l3r.io/.well-known/l3r-signing-keys.json) lists each key's id, algorithm,
public key and status, and the suites it accepts. A file passes only when its bytes match both hashes and the size,
the suite is accepted, and EVERY algorithm the suite names has a valid signature by a listed, unrevoked key: a hybrid
Ed25519 + ML-DSA-65 signature stays sound while either algorithm stands. --kid limits the keys accepted (several
allowed, so keys can rotate); --name checks the statement names the file you expected. Exit 0 when it verifies.

A key may be limited to some uses by its "use" list in the keys document: "files" (data file signatures),
"log-heads" (transparency log heads) and "answers" (signed answers). A key with a "use" list verifies only those; a
key without one verifies all three. The open MCP server signs answers with its own answer-only key, so a signature by
that key is never taken for a data file or a log head.

The transparency log (docs/verify.md): every signed file is an entry in an append-only Merkle log in the style
of RFC 6962 / RFC 9162 (leaf hash SHA-256(0x00 || canonical entry), node hash SHA-256(0x01 || left || right)), and
each publish run signs a tree head {type l3r-log-head/v1, log, tree_size, root_hash, timestamp} with the same hybrid
key. --log fetches the file's inclusion proof (or --log-proof reads a saved one), checks the head's signatures, that
the entry names this file's hashes and this signature's hash, and that the audit path leads to the head's root.
--consistency checks that a head you saved earlier is a prefix of a later one: nothing logged before was changed or
removed.
"""
from __future__ import annotations

import argparse
import base64
import binascii
import datetime as dt
import hashlib
import json
import ssl
import sys
import urllib.error
import urllib.parse
import urllib.request

KEYS_URL = "https://mcp.l3r.io/.well-known/l3r-signing-keys.json"
LOG_URL = "https://mcp.l3r.io/.well-known/l3r-log"
ALLOWED_HOSTS = ("mcp.l3r.io", "l3r.io")     # L3R's own hosts; --allow-host adds more
MAX_BYTES = 5 * 1024 * 1024                  # the most a fetch reads
TIMEOUT_S = 20                               # per connection attempt and read
MAX_REDIRECTS = 3
CLOCK_SKEW = dt.timedelta(minutes=5)         # how far in the future a signing time may be
USER_AGENT = "l3r-verify/3"
SUITES = {
    # suite id -> the algorithms that must ALL sign, the hashes the statement must carry, the ML-DSA context
    "sig/2026-12": {"algs": ["ed25519", "ml-dsa-65"], "hash": ["sha256", "sha3_256"], "ctx": "l3r-provenance-v1"},
}
USES = ("files", "log-heads", "answers")       # what a key's "use" list may name
CHUNK = 1 << 20


class Invalid(Exception):
    """The file or its signature does not verify."""


class FetchRefused(Invalid):
    """A network fetch was refused: not https, a host off the allowlist, too large, or network use was turned off."""


def canonical(obj) -> bytes:
    """The bytes signed: JSON with sorted keys, no whitespace, UTF-8 (RFC 8785 for the strings and integers used)."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def digest_stream(f) -> dict:
    """-> {sha256, sha3_256, bytes} of a binary stream, read a chunk at a time."""
    a, b, n = hashlib.sha256(), hashlib.sha3_256(), 0
    while True:
        chunk = f.read(CHUNK)
        if not chunk:
            break
        a.update(chunk)
        b.update(chunk)
        n += len(chunk)
    return {"sha256": a.hexdigest(), "sha3_256": b.hexdigest(), "bytes": n}


def key_id(alg: str, public: bytes) -> str:
    """A key's id: its algorithm and the first 16 hex of the SHA-256 of its raw public key."""
    return f"l3r-{alg}-{hashlib.sha256(public).hexdigest()[:16]}"


def _b64(value) -> bytes:
    """Strict base64 (no stray characters). Raises Invalid."""
    try:
        return base64.b64decode(value if isinstance(value, (str, bytes)) else "", validate=True)
    except (binascii.Error, ValueError):
        raise Invalid("malformed base64") from None


def _hex32(value) -> bytes:
    """A 32-byte hash given as hex. Raises Invalid."""
    try:
        b = bytes.fromhex(value) if isinstance(value, str) else b""
    except ValueError:
        b = b""
    if len(b) != 32:
        raise Invalid("a hash in the proof is not 32 bytes of hex")
    return b


# times: parsed as timezone-aware datetimes, never compared as strings

def parse_time(value, what: str = "time") -> dt.datetime:
    """An ISO 8601 time with a timezone (Z or an offset) -> an aware UTC datetime. Raises Invalid."""
    if not isinstance(value, str) or not value.strip():
        raise Invalid(f"the {what} is missing")
    s = value.strip()
    if s[-1:] in ("Z", "z"):
        s = s[:-1] + "+00:00"
    try:
        t = dt.datetime.fromisoformat(s)
    except ValueError:
        raise Invalid(f"the {what} {value!r} is not an ISO 8601 time") from None
    if t.tzinfo is None or t.utcoffset() is None:
        raise Invalid(f"the {what} {value!r} has no timezone")
    return t.astimezone(dt.timezone.utc)


def utc_now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


# signatures

def _verify_one(alg: str, public: bytes, sig: bytes, msg: bytes, ctx: str) -> bool:
    from cryptography.exceptions import InvalidSignature
    try:
        if alg == "ed25519":
            from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
            Ed25519PublicKey.from_public_bytes(public).verify(sig, msg)
        elif alg == "ml-dsa-65":
            from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PublicKey
            MLDSA65PublicKey.from_public_bytes(public).verify(sig, msg, ctx.encode())
        else:
            return False
        return True
    except (InvalidSignature, ValueError):
        return False


def key_allows(key: dict, use) -> bool:
    """Whether a keys-document entry may verify a signature for `use` (one of USES; None: any use). A key with no
    "use" list may verify all; a malformed list verifies nothing."""
    if use is None or "use" not in key:
        return True
    uses = key.get("use")
    return isinstance(uses, list) and use in uses


def verify_signature(sigdoc: dict, keys_doc: dict, kids=None, use=None) -> dict:
    """Check the signatures over the statement (not the file's bytes). use: what the signature is for ("files",
    "log-heads" or "answers"); a key limited to other uses is not used. -> the statement. Raises Invalid."""
    if not isinstance(sigdoc, dict) or not isinstance(keys_doc, dict):
        raise Invalid("the signature or keys document is not a JSON object")
    st = sigdoc.get("statement")
    if not isinstance(st, dict):
        raise Invalid("no statement")
    suite = st.get("suite")
    spec = SUITES.get(suite) if isinstance(suite, str) else None
    if spec is None or suite not in (keys_doc.get("accept") or []):
        raise Invalid(f"suite {suite!r} is not accepted")
    allowed = set(kids) if kids else None
    keys = {}
    for k in keys_doc.get("keys") or []:
        if not isinstance(k, dict) or k.get("status") == "revoked":
            continue
        if allowed is not None and k.get("kid") not in allowed:
            continue
        if not key_allows(k, use):
            continue                       # e.g. the answer-only key never verifies a data file or a log head
        try:
            pub = _b64(k.get("public"))
        except Invalid:
            continue
        if not isinstance(k.get("alg"), str) or key_id(k["alg"], pub) != k.get("kid"):
            continue                       # a key whose id is not its own hash is never used
        keys[k["kid"]] = (k["alg"], pub)
    msg = canonical(st)
    signer_kids = st.get("kids") if isinstance(st.get("kids"), list) else []
    good = set()
    for s in sigdoc.get("signatures") or []:
        if not isinstance(s, dict):
            continue
        got = keys.get(s.get("kid"))
        if not got or got[0] != s.get("alg") or s.get("kid") not in signer_kids:
            continue
        try:
            sig = _b64(s.get("sig"))
        except Invalid:
            continue
        if _verify_one(got[0], got[1], sig, msg, spec["ctx"]):
            good.add(got[0])
    missing = [a for a in spec["algs"] if a not in good]
    if missing:
        raise Invalid(f"no valid signature by an accepted key for: {', '.join(missing)}")
    return st


def verify_bytes_digest(st: dict, got: dict) -> None:
    spec = SUITES[st["suite"]]
    for h in spec["hash"] + ["bytes"]:
        if st.get(h) != got[h]:
            raise Invalid(f"{h} does not match the file")


def verify(path: str, sigdoc: dict, keys_doc: dict, kids=None, name=None) -> dict:
    """Verify a file on disk against its signature document. -> the statement. Raises Invalid."""
    st = verify_signature(sigdoc, keys_doc, kids, use="files")
    # a file statement names its key and carries no type: a signed answer or log head is never taken for a file
    if "type" in st or not isinstance(st.get("key"), str) or not st["key"]:
        raise Invalid(f"this is not a data file signature (type {st.get('type')!r})")
    if name is not None and st.get("key") != name and not str(st.get("key", "")).endswith("/" + name):
        raise Invalid(f"the signature is for {st.get('key')!r}, not {name!r}")
    with open(path, "rb") as f:
        verify_bytes_digest(st, digest_stream(f))
    return st


# Athena answers, every open MCP tool result and the payee check
ANSWER_TYPES = ("l3r-payee-check/v1", "l3r-athena-answer/v1", "l3r-open-mcp-answer/v1")
MCP_PROOF_KEY = "l3r_proof"


def mcp_answer_body(result: dict) -> dict:
    """The part of an open MCP tools/call result its proof covers: the structured content and the text blocks (the
    card), in order. Images and _meta are not covered."""
    return {"structuredContent": result.get("structuredContent"),
            "text": [c.get("text") for c in result.get("content") or []
                     if isinstance(c, dict) and c.get("type") == "text"]}


def _answer_parts(answer: dict):
    """-> (proof, body) for an answer with its proof inside: an Athena or payee answer ({..., 'proof'}), or an open
    MCP tools/call result (the JSON-RPC response or its 'result', the proof in _meta.l3r_proof)."""
    if isinstance(answer, dict) and isinstance(answer.get("result"), dict) and "jsonrpc" in answer:
        answer = answer["result"]
    if not isinstance(answer, dict):
        return None, None
    meta = answer.get("_meta")
    if isinstance(meta, dict) and MCP_PROOF_KEY in meta:
        return meta[MCP_PROOF_KEY], mcp_answer_body(answer)
    return answer.get("proof"), {k: v for k, v in answer.items() if k != "proof"}


def answer_digest(body: dict) -> dict:
    """-> {sha256, sha3_256, bytes} of an answer's canonical JSON (its structured content without 'proof')."""
    raw = canonical(body)
    return {"sha256": hashlib.sha256(raw).hexdigest(), "sha3_256": hashlib.sha3_256(raw).hexdigest(), "bytes": len(raw)}


def verify_answer(answer: dict, keys_doc: dict, kids=None, now=None) -> dict:
    """Verify a signed answer (JSON with its 'proof' inside, e.g. an Athena answer). -> the statement. Raises
    Invalid. now: the time to check the expiry at, an aware datetime or an ISO string with a timezone (default the
    current time; '' skips the expiry check)."""
    proof, body = _answer_parts(answer)
    if not isinstance(proof, dict) or proof.get("status") != "SIGNED":
        why = proof.get("reason") if isinstance(proof, dict) else None
        raise Invalid("the answer carries no signed proof" + (f" ({why})" if why else ""))
    st = verify_signature(proof, keys_doc, kids, use="answers")
    if st.get("type") not in ANSWER_TYPES:
        raise Invalid(f"the statement type {st.get('type')!r} is not an answer this script checks")
    verify_bytes_digest(st, answer_digest(body))
    if now != "":
        at = now if isinstance(now, dt.datetime) else (parse_time(now, "--at time") if now else utc_now())
        if at.tzinfo is None:
            raise Invalid("the check time has no timezone")
        expires = parse_time(st.get("expires"), "expiry")
        if at >= expires:
            raise Invalid(f"the proof expired at {st.get('expires')}")
        if st.get("checked_at") is not None:
            signed = parse_time(st.get("checked_at"), "signing time")
            if signed > expires:
                raise Invalid("the proof was signed after it expires")
            if signed > at + CLOCK_SKEW:
                raise Invalid(f"the proof was signed at {st.get('checked_at')}, after the check time")
    return st


# the transparency log (RFC 9162 section 2.1 verification algorithms)

HEAD_TYPE = "l3r-log-head/v1"
ENTRY_FIELDS = ("key", "sha256", "sha3_256", "bytes", "written_at")


def leaf_hash(entry: dict) -> bytes:
    return hashlib.sha256(b"\x00" + canonical(entry)).digest()


def node_hash(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def _is_int(v) -> bool:
    return isinstance(v, int) and not isinstance(v, bool)


def root_from_inclusion(index: int, size: int, leaf: bytes, path: list) -> bytes:
    """The root an audit path leads to (RFC 9162 2.1.3.2). Raises Invalid on a malformed path."""
    if not (_is_int(index) and _is_int(size)) or not 0 <= index < size:
        raise Invalid(f"index {index!r} is outside a tree of {size!r}")
    fn, sn, r = index, size - 1, leaf
    for p in path:
        if sn == 0:
            raise Invalid("the audit path is too long")
        if fn & 1 or fn == sn:
            r = node_hash(p, r)
            while not fn & 1 and fn != 0:
                fn >>= 1
                sn >>= 1
        else:
            r = node_hash(r, p)
        fn >>= 1
        sn >>= 1
    if sn != 0:
        raise Invalid("the audit path is too short")
    return r


def consistent(first: int, second: int, first_root: bytes, second_root: bytes, proof: list) -> bool:
    """Whether a tree of `second` leaves extends the tree of `first` leaves unchanged (RFC 9162 2.1.4.2)."""
    if not (_is_int(first) and _is_int(second)) or not 0 <= first <= second:
        return False
    if first == second:
        return not proof and first_root == second_root
    if first == 0:
        return not proof
    if not proof:
        return False
    if first & (first - 1) == 0:
        proof = [first_root] + list(proof)
    fn, sn = first - 1, second - 1
    while fn & 1:
        fn >>= 1
        sn >>= 1
    fr = sr = proof[0]
    for c in proof[1:]:
        if sn == 0:
            return False
        if fn & 1 or fn == sn:
            fr, sr = node_hash(c, fr), node_hash(c, sr)
            while not fn & 1 and fn != 0:
                fn >>= 1
                sn >>= 1
        else:
            sr = node_hash(sr, c)
        fn >>= 1
        sn >>= 1
    return sn == 0 and fr == first_root and sr == second_root


def verify_head(head: dict, keys_doc: dict, kids=None) -> dict:
    """A signed tree head's statement, its signatures checked. Raises Invalid."""
    st = verify_signature(head, keys_doc, kids, use="log-heads")
    if st.get("type") != HEAD_TYPE or not _is_int(st.get("tree_size")) or st["tree_size"] < 0:
        raise Invalid(f"not a log head ({st.get('type')!r})")
    _hex32(st.get("root_hash"))
    return st


def verify_inclusion(proof_doc: dict, keys_doc: dict, file_st: dict = None, sigdoc: dict = None, kids=None) -> dict:
    """Check an inclusion proof (GET <log>/inclusion?key=...): the head is signed, the entry matches the file's
    signature statement and the signature document's hash, and the audit path leads to the head's root. -> the head
    statement. Raises Invalid."""
    if not isinstance(proof_doc, dict):
        raise Invalid("the inclusion proof is not a JSON object")
    head = verify_head(proof_doc.get("head") or {}, keys_doc, kids)
    entry = proof_doc.get("entry")
    if not isinstance(entry, dict):
        raise Invalid("the inclusion proof has no entry")
    idx, size = proof_doc.get("index"), proof_doc.get("tree_size")
    if size != head["tree_size"]:
        raise Invalid("the proof is for another tree size than its head")
    if file_st is not None:
        for f in ENTRY_FIELDS:
            if entry.get(f) != file_st.get(f):
                raise Invalid(f"the log entry's {f} does not match the signature")
    if sigdoc is not None and entry.get("sig_sha256") != hashlib.sha256(canonical(sigdoc)).hexdigest():
        raise Invalid("the log entry names another signature document")
    path = [_hex32(h) for h in proof_doc.get("audit_path") or []]
    if root_from_inclusion(idx, size, leaf_hash(entry), path) != _hex32(head.get("root_hash")):
        raise Invalid("the audit path does not lead to the signed root")
    return head


def verify_consistency(old: dict, new: dict, proof_doc: dict, keys_doc: dict, kids=None) -> tuple:
    """Check that the newer signed head extends the older one. -> (old statement, new statement). Raises Invalid."""
    a, b = verify_head(old, keys_doc, kids), verify_head(new, keys_doc, kids)
    if a.get("log") != b.get("log"):
        raise Invalid("the heads are from different logs")
    if not isinstance(proof_doc, dict) or \
            (proof_doc.get("first"), proof_doc.get("second")) != (a["tree_size"], b["tree_size"]):
        raise Invalid("the proof is for other tree sizes")
    proof = [_hex32(h) for h in proof_doc.get("proof") or []]
    if not consistent(a["tree_size"], b["tree_size"], _hex32(a["root_hash"]), _hex32(b["root_hash"]), proof):
        raise Invalid(f"the log at {b['tree_size']} does not extend the log at {a['tree_size']}")
    return a, b


# loading: a local file and a network fetch are separate functions, picked by the flag, never by the value's shape

def load_file(path: str) -> dict:
    """Read JSON from a local file. Never touches the network."""
    if "://" in str(path):
        raise Invalid(f"{path!r} is a URL, not a file: use the matching --...-url / --log flag to fetch it")
    with open(path, "rb") as f:
        return json.loads(f.read())


def check_url(url: str, hosts) -> str:
    """The URL if it may be fetched: https, no user info, the default port, a host on the allowlist (exact match).
    Raises FetchRefused."""
    try:
        u = urllib.parse.urlsplit(url)
        port = u.port
    except ValueError:
        raise FetchRefused(f"{url!r} is not a valid URL") from None
    if u.scheme != "https":
        raise FetchRefused(f"only https is fetched, not {url!r}")
    if u.username is not None or u.password is not None:
        raise FetchRefused(f"a URL with user info is refused: {url!r}")
    if port not in (None, 443):
        raise FetchRefused(f"only the default https port is fetched: {url!r}")
    host = (u.hostname or "").rstrip(".").lower()
    if host not in {h.lower() for h in hosts}:
        raise FetchRefused(f"host {host!r} is not allowed (allowed: {', '.join(sorted(hosts))}; add one with "
                           f"--allow-host)")
    return url


class _AllowlistRedirect(urllib.request.HTTPRedirectHandler):
    """Follows a redirect only to an https URL on the allowlist, at most MAX_REDIRECTS times."""
    max_redirections = MAX_REDIRECTS

    def __init__(self, hosts):
        super().__init__()
        self.hosts = tuple(hosts)

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        newurl = urllib.parse.urljoin(req.full_url, newurl)
        check_url(newurl, self.hosts)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def build_opener(hosts, extra_handlers=()):
    """A urllib opener that verifies TLS (1.2 or newer) and checks every redirect hop against the allowlist."""
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    return urllib.request.build_opener(urllib.request.HTTPSHandler(context=ctx), _AllowlistRedirect(hosts),
                                       *extra_handlers)


def fetch_json(url: str, hosts=ALLOWED_HOSTS, max_bytes: int = MAX_BYTES, timeout: float = TIMEOUT_S,
               opener=None) -> dict:
    """Fetch JSON over https from an allowed host, reading at most max_bytes. Raises FetchRefused or Invalid."""
    check_url(url, hosts)
    opener = opener or build_opener(hosts)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
    try:
        with opener.open(req, timeout=timeout) as r:
            check_url(r.geturl(), hosts)                  # the final URL, after any redirect
            length = r.headers.get("Content-Length")
            if length is not None and length.strip().isdigit() and int(length) > max_bytes:
                raise FetchRefused(f"the response is {int(length)} bytes, over the {max_bytes} byte cap")
            raw = r.read(max_bytes + 1)
    except urllib.error.HTTPError as e:
        raise Invalid(f"{url} answered HTTP {e.code}") from None
    except urllib.error.URLError as e:
        if isinstance(e.reason, Invalid):
            raise e.reason from None
        raise Invalid(f"could not fetch {url}: {e.reason}") from None
    if len(raw) > max_bytes:
        raise FetchRefused(f"the response is over the {max_bytes} byte cap")
    try:
        return json.loads(raw)
    except ValueError:
        raise Invalid(f"{url} did not return JSON") from None


class Fetcher:
    """The network side, as configured on the command line. offline=True refuses every fetch."""

    def __init__(self, hosts=ALLOWED_HOSTS, max_bytes=MAX_BYTES, timeout=TIMEOUT_S, offline=False, opener=None):
        self.hosts, self.max_bytes, self.timeout, self.offline, self.opener = \
            tuple(hosts), max_bytes, timeout, offline, opener

    def json(self, url: str) -> dict:
        if self.offline:
            raise FetchRefused(f"--offline: not fetching {url}")
        return fetch_json(url, self.hosts, self.max_bytes, self.timeout, self.opener)

    def log(self, base: str, path: str, params: dict) -> dict:
        return self.json(base.rstrip("/") + "/" + path + ("?" + urllib.parse.urlencode(params) if params else ""))


def main(argv=None, opener=None) -> int:
    ap = argparse.ArgumentParser(description="Verify an L3R data file against its .sig.json, or a signed answer")
    ap.add_argument("file", nargs="?", help="the data file (local)")
    ap.add_argument("sig", nargs="?", help="its .sig.json (local)")
    ap.add_argument("--answer", help="a signed answer saved as JSON (local), its proof inside")
    ap.add_argument("--at", help="with --answer: check the expiry at this ISO time (with a timezone) instead of now")
    keys = ap.add_mutually_exclusive_group()
    keys.add_argument("--keys-file", "--keys", dest="keys_file", metavar="PATH",
                      help="a keys document you saved (local)")
    keys.add_argument("--keys-url", metavar="URL", help=f"fetch the keys document from this URL (default {KEYS_URL})")
    ap.add_argument("--kid", action="append", help="accept only these key ids (repeat for several)")
    ap.add_argument("--name", help="the file key or file name the signature must name")
    log = ap.add_mutually_exclusive_group()
    log.add_argument("--log", nargs="?", const=LOG_URL, default=None, metavar="LOG_URL",
                     help="also check the file is in the transparency log, fetching the proof from the log "
                          "(default %(const)s)")
    log.add_argument("--log-proof", metavar="PROOF.json", help="also check the file is in the log, with an inclusion "
                                                               "proof you saved (local)")
    ap.add_argument("--consistency", nargs="+", metavar="HEAD.json",
                    help="a signed log head you saved, and optionally a later one (local; default the log's current "
                         "head): check the later log extends the earlier one")
    ap.add_argument("--proof", help="with --consistency: a consistency proof you saved (local)")
    ap.add_argument("--offline", action="store_true", help="never use the network")
    ap.add_argument("--allow-host", action="append", default=[], metavar="HOST",
                    help="also allow fetches from this host (exact name; repeat for several)")
    ap.add_argument("--max-bytes", type=int, default=MAX_BYTES, help="the most a fetch reads (default %(default)s)")
    ap.add_argument("--timeout", type=float, default=TIMEOUT_S, help="seconds per fetch (default %(default)s)")
    a = ap.parse_args(argv)
    net = Fetcher(ALLOWED_HOSTS + tuple(a.allow_host), a.max_bytes, a.timeout, a.offline, opener)

    def keys_doc():
        return load_file(a.keys_file) if a.keys_file else net.json(a.keys_url or KEYS_URL)

    errors = (Invalid, KeyError, TypeError, ValueError, OSError)
    if a.consistency:
        base = a.log or LOG_URL
        try:
            old = load_file(a.consistency[0])
            new = load_file(a.consistency[1]) if len(a.consistency) > 1 else net.log(base, "head.json", {})
            m, n = old["statement"]["tree_size"], new["statement"]["tree_size"]
            proof = load_file(a.proof) if a.proof else net.log(base, "consistency", {"first": m, "second": n})
            st_a, st_b = verify_consistency(old, new, proof, keys_doc(), a.kid)
        except errors as e:
            print(f"FAILED: {e}")
            return 1
        print(f"OK log {st_b['log']} at {st_b['tree_size']} (root {st_b['root_hash'][:16]}...) extends "
              f"{st_a['tree_size']} (root {st_a['root_hash'][:16]}...)")
        return 0
    if a.answer:
        try:
            st = verify_answer(load_file(a.answer), keys_doc(), a.kid, a.at)
        except errors as e:
            print(f"FAILED: {e}")
            return 1
        print(f"OK {st['type']} sha256={st['sha256']} checked_at={st.get('checked_at')} expires={st.get('expires')} "
              f"suite={st['suite']} kids={','.join(st.get('kids') or [])}")
        return 0
    if not (a.file and a.sig):
        ap.error("give FILE and SIG, or --answer ANSWER.json, or --consistency HEAD.json")
    try:
        kd = keys_doc()
        sigdoc = load_file(a.sig)
        st = verify(a.file, sigdoc, kd, a.kid, a.name)
        head = proof = None
        if a.log or a.log_proof:
            proof = load_file(a.log_proof) if a.log_proof else net.log(a.log, "inclusion", {"key": st["key"]})
            head = verify_inclusion(proof, kd, st, sigdoc, a.kid)
    except errors as e:
        print(f"FAILED: {e}")
        return 1
    if head:
        print(f"OK logged at index {proof['index']} of {head.get('log')} (tree size {head['tree_size']}, root "
              f"{head['root_hash'][:16]}..., signed {head.get('timestamp')})")
    print(f"OK {st['key']} sha256={st['sha256']} bytes={st['bytes']} written_at={st.get('written_at')} "
          f"suite={st['suite']} kids={','.join(st.get('kids') or [])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
