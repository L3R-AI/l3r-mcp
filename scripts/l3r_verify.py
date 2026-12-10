#!/usr/bin/env python3
"""Check an L3R data file against its signature (<file>.sig.json) and L3R's published signing keys.

    python3 l3r_verify.py FILE SIG.json [--keys URL_OR_PATH] [--kid KID ...] [--name KEY]

Needs Python 3.9+ and `cryptography` 48 or newer (pip install "cryptography>=48"); nothing else.

A signature file holds a statement (the file's key, SHA-256, SHA3-256, size in bytes, when it was written, the suite
and the signer key ids) and one signature per algorithm over the statement's canonical JSON (sorted keys, no spaces,
UTF-8). The keys document (https://mcp.l3r.io/.well-known/l3r-signing-keys.json) lists each key's id, algorithm,
public key and status, and the suites it accepts. A file passes only when its bytes match both hashes and the size,
the suite is accepted, and EVERY algorithm the suite names has a valid signature by a listed, unrevoked key: a hybrid
Ed25519 + ML-DSA-65 signature stays sound while either algorithm stands. --kid limits the keys accepted (several
allowed, so keys can rotate); --name checks the statement names the file you expected. Exit 0 when it verifies.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import sys
import urllib.request

KEYS_URL = "https://mcp.l3r.io/.well-known/l3r-signing-keys.json"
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


def load_json(src: str) -> dict:
    if src.startswith("https://"):
        req = urllib.request.Request(src, headers={"user-agent": "l3r-verify/1"})
        with urllib.request.urlopen(req, timeout=30) as r:  # noqa: S310 - https only
            return json.loads(r.read())
    with open(src, "rb") as f:
        return json.loads(f.read())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Verify an L3R data file against its .sig.json")
    ap.add_argument("file")
    ap.add_argument("sig")
    ap.add_argument("--keys", default=KEYS_URL, help="the keys document: an https URL or a local path")
    ap.add_argument("--kid", action="append", help="accept only these key ids (repeat for several)")
    ap.add_argument("--name", help="the file key or file name the signature must name")
    a = ap.parse_args(argv)
    try:
        st = verify(a.file, load_json(a.sig), load_json(a.keys), a.kid, a.name)
    except Invalid as e:
        print(f"FAILED: {e}")
        return 1
    print(f"OK {st['key']} sha256={st['sha256']} bytes={st['bytes']} written_at={st.get('written_at')} "
          f"suite={st['suite']} kids={','.join(st['kids'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
