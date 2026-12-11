#!/usr/bin/env python3
"""Check an L3R data file against its signature (<file>.sig.json) and L3R's published signing keys.

    python3 l3r_verify.py FILE SIG.json [--keys URL_OR_PATH] [--kid KID ...] [--name KEY]
    python3 l3r_verify.py FILE SIG.json --log [LOG_URL_OR_PROOF.json]   also check the file is in the public log
    python3 l3r_verify.py --answer ANSWER.json [--at ISO_TIME] [--keys URL_OR_PATH] [--kid KID ...]
    python3 l3r_verify.py --consistency OLD_HEAD.json [NEW_HEAD.json] [--log LOG_URL] [--proof PROOF.json]

Needs Python 3.9+ and `cryptography` 48 or newer (pip install "cryptography>=48"); nothing else.

A signature file holds a statement (the file's key, SHA-256, SHA3-256, size in bytes, when it was written, the suite
and the signer key ids) and one signature per algorithm over the statement's canonical JSON (sorted keys, no spaces,
UTF-8). The keys document (https://mcp.l3r.io/.well-known/l3r-signing-keys.json) lists each key's id, algorithm,
public key and status, and the suites it accepts. A file passes only when its bytes match both hashes and the size,
the suite is accepted, and EVERY algorithm the suite names has a valid signature by a listed, unrevoked key: a hybrid
Ed25519 + ML-DSA-65 signature stays sound while either algorithm stands. --kid limits the keys accepted (several
allowed, so keys can rotate); --name checks the statement names the file you expected. Exit 0 when it verifies.

The transparency log (docs/verify.md): every signed file is an entry in an append-only Merkle log in the style
of RFC 6962 / RFC 9162 (leaf hash SHA-256(0x00 || canonical entry), node hash SHA-256(0x01 || left || right)), and
each publish run signs a tree head {type l3r-log-head/v1, log, tree_size, root_hash, timestamp} with the same hybrid
key. --log fetches the file's inclusion proof (or reads a saved one), checks the head's signatures, that the entry
names this file's hashes and this signature's hash, and that the audit path leads to the head's root.
--consistency checks that a head you saved earlier is a prefix of a later one: nothing logged before was changed or
removed.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import sys
import urllib.request

KEYS_URL = "https://mcp.l3r.io/.well-known/l3r-signing-keys.json"
LOG_URL = "https://mcp.l3r.io/.well-known/l3r-log"
SUITES = {
    # suite id -> the algorithms that must ALL sign, the hashes the statement must carry, the ML-DSA context
    "sig/2026-12": {"algs": ["ed25519", "ml-dsa-65"], "hash": ["sha256", "sha3_256"], "ctx": "l3r-provenance-v1"},
}
CHUNK = 1 << 20


class Invalid(Exception):
    """The file or its signature does not verify."""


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


def verify_signature(sigdoc: dict, keys_doc: dict, kids=None) -> dict:
    """Check the signatures over the statement (not the file's bytes). -> the statement. Raises Invalid."""
    st = sigdoc.get("statement")
    if not isinstance(st, dict):
        raise Invalid("no statement")
    suite = st.get("suite")
    spec = SUITES.get(suite)
    if spec is None or suite not in (keys_doc.get("accept") or []):
        raise Invalid(f"suite {suite!r} is not accepted")
    allowed = set(kids) if kids else None
    keys = {}
    for k in keys_doc.get("keys") or []:
        if k.get("status") == "revoked" or (allowed is not None and k.get("kid") not in allowed):
            continue
        pub = base64.b64decode(k["public"])
        if key_id(k["alg"], pub) != k["kid"]:
            continue                       # a key whose id is not its own hash is never used
        keys[k["kid"]] = (k["alg"], pub)
    msg = canonical(st)
    good = set()
    for s in sigdoc.get("signatures") or []:
        got = keys.get(s.get("kid"))
        if got and got[0] == s.get("alg") and s.get("kid") in (st.get("kids") or []) and \
                _verify_one(got[0], got[1], base64.b64decode(s.get("sig") or ""), msg, spec["ctx"]):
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
    st = verify_signature(sigdoc, keys_doc, kids)
    if name is not None and st.get("key") != name and not str(st.get("key", "")).endswith("/" + name):
        raise Invalid(f"the signature is for {st.get('key')!r}, not {name!r}")
    with open(path, "rb") as f:
        verify_bytes_digest(st, digest_stream(f))
    return st


# Athena answers and every open MCP tool result
ANSWER_TYPES = ("l3r-athena-answer/v1", "l3r-open-mcp-answer/v1")
MCP_PROOF_KEY = "l3r_proof"


def mcp_answer_body(result: dict) -> dict:
    """The part of an open MCP tools/call result its proof covers: the structured content and the text blocks (the
    card), in order. Images and _meta are not covered."""
    return {"structuredContent": result.get("structuredContent"),
            "text": [c.get("text") for c in result.get("content") or []
                     if isinstance(c, dict) and c.get("type") == "text"]}


def _answer_parts(answer: dict):
    """-> (proof, body) for an answer with its proof inside: an Athena answer ({..., 'proof'}), or an open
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
    Invalid. now: an ISO time to check the expiry against (default the current time; '' skips the expiry check)."""
    import datetime as dt
    proof, body = _answer_parts(answer)
    if not isinstance(proof, dict) or proof.get("status") != "SIGNED":
        why = proof.get("reason") if isinstance(proof, dict) else None
        raise Invalid("the answer carries no signed proof" + (f" ({why})" if why else ""))
    st = verify_signature(proof, keys_doc, kids)
    if st.get("type") not in ANSWER_TYPES:
        raise Invalid(f"the statement type {st.get('type')!r} is not an answer this script checks")
    verify_bytes_digest(st, answer_digest(body))
    if now != "":
        t = now or dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if str(st.get("expires") or "") < t:
            raise Invalid(f"the proof expired at {st.get('expires')}")
    return st


# the transparency log (RFC 9162 section 2.1 verification algorithms)

HEAD_TYPE = "l3r-log-head/v1"
ENTRY_FIELDS = ("key", "sha256", "sha3_256", "bytes", "written_at")


def leaf_hash(entry: dict) -> bytes:
    return hashlib.sha256(b"\x00" + canonical(entry)).digest()


def node_hash(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def root_from_inclusion(index: int, size: int, leaf: bytes, path: list) -> bytes:
    """The root an audit path leads to (RFC 9162 2.1.3.2). Raises Invalid on a malformed path."""
    if not 0 <= index < size:
        raise Invalid(f"index {index} is outside a tree of {size}")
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
    if not 0 <= first <= second:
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
    st = verify_signature(head, keys_doc, kids)
    if st.get("type") != HEAD_TYPE or not isinstance(st.get("tree_size"), int):
        raise Invalid(f"not a log head ({st.get('type')!r})")
    return st


def verify_inclusion(proof_doc: dict, keys_doc: dict, file_st: dict = None, sigdoc: dict = None, kids=None) -> dict:
    """Check an inclusion proof (GET <log>/inclusion?key=...): the head is signed, the entry matches the file's
    signature statement and the signature document's hash, and the audit path leads to the head's root. -> the head
    statement. Raises Invalid."""
    head = verify_head(proof_doc.get("head") or {}, keys_doc, kids)
    entry = proof_doc.get("entry") or {}
    idx, size = proof_doc.get("index"), proof_doc.get("tree_size")
    if size != head["tree_size"]:
        raise Invalid("the proof is for another tree size than its head")
    if file_st is not None:
        for f in ENTRY_FIELDS:
            if entry.get(f) != file_st.get(f):
                raise Invalid(f"the log entry's {f} does not match the signature")
    if sigdoc is not None and entry.get("sig_sha256") != hashlib.sha256(canonical(sigdoc)).hexdigest():
        raise Invalid("the log entry names another signature document")
    path = [bytes.fromhex(h) for h in proof_doc.get("audit_path") or []]
    if root_from_inclusion(idx, size, leaf_hash(entry), path).hex() != head.get("root_hash"):
        raise Invalid("the audit path does not lead to the signed root")
    return head


def verify_consistency(old: dict, new: dict, proof_doc: dict, keys_doc: dict, kids=None) -> tuple:
    """Check that the newer signed head extends the older one. -> (old statement, new statement). Raises Invalid."""
    a, b = verify_head(old, keys_doc, kids), verify_head(new, keys_doc, kids)
    if a.get("log") != b.get("log"):
        raise Invalid("the heads are from different logs")
    if (proof_doc.get("first"), proof_doc.get("second")) != (a["tree_size"], b["tree_size"]):
        raise Invalid("the proof is for other tree sizes")
    proof = [bytes.fromhex(h) for h in proof_doc.get("proof") or []]
    if not consistent(a["tree_size"], b["tree_size"], bytes.fromhex(a["root_hash"]), bytes.fromhex(b["root_hash"]),
                      proof):
        raise Invalid(f"the log at {b['tree_size']} does not extend the log at {a['tree_size']}")
    return a, b


def _log_get(base: str, path: str, params: dict) -> dict:
    import urllib.parse
    return load_json(base.rstrip("/") + "/" + path + ("?" + urllib.parse.urlencode(params) if params else ""))


def load_json(src: str) -> dict:
    if src.startswith("https://"):
        req = urllib.request.Request(src, headers={"user-agent": "l3r-verify/1"})
        with urllib.request.urlopen(req, timeout=30) as r:  # noqa: S310 - https only
            return json.loads(r.read())
    with open(src, "rb") as f:
        return json.loads(f.read())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Verify an L3R data file against its .sig.json, or a signed answer")
    ap.add_argument("file", nargs="?")
    ap.add_argument("sig", nargs="?")
    ap.add_argument("--answer", help="a signed answer (JSON, its proof inside, e.g. an Athena answer), not a file")
    ap.add_argument("--at", help="with --answer: check the expiry at this ISO time instead of now")
    ap.add_argument("--keys", default=KEYS_URL, help="the keys document: an https URL or a local path")
    ap.add_argument("--kid", action="append", help="accept only these key ids (repeat for several)")
    ap.add_argument("--name", help="the file key or file name the signature must name")
    ap.add_argument("--log", nargs="?", const=LOG_URL, default=None,
                    help="also check the file is in the transparency log: the log's URL (default %(const)s) or a "
                         "saved inclusion proof (JSON)")
    ap.add_argument("--consistency", nargs="+", metavar="HEAD.json",
                    help="a signed log head you saved, and optionally a later one (default the log's current head): "
                         "check the later log extends the earlier one")
    ap.add_argument("--proof", help="with --consistency: a saved consistency proof instead of asking the log")
    a = ap.parse_args(argv)
    if a.consistency:
        base = a.log or LOG_URL
        try:
            old = load_json(a.consistency[0])
            new = load_json(a.consistency[1]) if len(a.consistency) > 1 else _log_get(base, "head.json", {})
            m, n = old["statement"]["tree_size"], new["statement"]["tree_size"]
            proof = load_json(a.proof) if a.proof else _log_get(base, "consistency", {"first": m, "second": n})
            st_a, st_b = verify_consistency(old, new, proof, load_json(a.keys), a.kid)
        except (Invalid, KeyError, TypeError, ValueError, OSError) as e:
            print(f"FAILED: {e}")
            return 1
        print(f"OK log {st_b['log']} at {st_b['tree_size']} (root {st_b['root_hash'][:16]}...) extends "
              f"{st_a['tree_size']} (root {st_a['root_hash'][:16]}...)")
        return 0
    if a.answer:
        try:
            st = verify_answer(load_json(a.answer), load_json(a.keys), a.kid, a.at)
        except Invalid as e:
            print(f"FAILED: {e}")
            return 1
        print(f"OK {st['type']} sha256={st['sha256']} checked_at={st['checked_at']} expires={st['expires']} "
              f"suite={st['suite']} kids={','.join(st['kids'])}")
        return 0
    if not (a.file and a.sig):
        ap.error("give FILE and SIG, or --answer ANSWER.json")
    try:
        keys = load_json(a.keys)
        sigdoc = load_json(a.sig)
        st = verify(a.file, sigdoc, keys, a.kid, a.name)
        head = None
        if a.log:
            if a.log.startswith("https://"):
                proof = _log_get(a.log, "inclusion", {"key": st["key"]})
            else:
                proof = load_json(a.log)
            head = verify_inclusion(proof, keys, st, sigdoc, a.kid)
    except (Invalid, KeyError, TypeError, ValueError, OSError) as e:
        print(f"FAILED: {e}")
        return 1
    if head:
        print(f"OK logged at index {proof['index']} of {head['log']} (tree size {head['tree_size']}, root "
              f"{head['root_hash'][:16]}..., signed {head['timestamp']})")
    print(f"OK {st['key']} sha256={st['sha256']} bytes={st['bytes']} written_at={st.get('written_at')} "
          f"suite={st['suite']} kids={','.join(st['kids'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
