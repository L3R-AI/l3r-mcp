# SPDX-License-Identifier: MIT
# Copyright (c) 2026 L3R, Inc.
"""Negative tests for scripts/l3r_verify.py: each tampered, wrongly keyed, expired, badly proven, off-allowlist or
oversized input must fail. A positive control beside each shows the failure is caused by the one change made.

    python3 -m unittest discover -s tests

No network: fetches go through a fake https handler.
"""
from __future__ import annotations

import base64
import datetime as dt
import email.message
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
import urllib.request
import urllib.response

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import l3r_verify as V  # noqa: E402

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey  # noqa: E402
from cryptography.hazmat.primitives.asymmetric.mldsa import MLDSA65PrivateKey  # noqa: E402

SUITE = "sig/2026-12"
CTX = V.SUITES[SUITE]["ctx"].encode()


class Signer:
    """A throwaway hybrid key pair."""

    def __init__(self):
        self.ed, self.ml = Ed25519PrivateKey.generate(), MLDSA65PrivateKey.generate()
        self.pub = {"ed25519": self.ed.public_key().public_bytes_raw(),
                    "ml-dsa-65": self.ml.public_key().public_bytes_raw()}
        self.kids = [V.key_id(a, self.pub[a]) for a in ("ed25519", "ml-dsa-65")]

    def keys_doc(self, status="active"):
        return {"v": 1, "accept": [SUITE],
                "keys": [{"kid": V.key_id(a, p), "alg": a, "public": base64.b64encode(p).decode(), "status": status}
                         for a, p in self.pub.items()]}

    def sign(self, statement: dict) -> dict:
        st = dict(statement, suite=SUITE, kids=self.kids)
        msg = V.canonical(st)
        return {"statement": st, "signatures": [
            {"alg": "ed25519", "kid": self.kids[0], "sig": base64.b64encode(self.ed.sign(msg)).decode()},
            {"alg": "ml-dsa-65", "kid": self.kids[1], "sig": base64.b64encode(self.ml.sign(msg, CTX)).decode()}]}


SIGNER = Signer()
OTHER = Signer()


def file_statement(data: bytes, key="city_facts/_refreshed/x/2026-12-09.json") -> dict:
    return {"v": 1, "key": key, "sha256": hashlib.sha256(data).hexdigest(),
            "sha3_256": hashlib.sha3_256(data).hexdigest(), "bytes": len(data), "written_at": "2026-12-09T00:00:00Z"}


def write_json(path: str, obj) -> None:
    with open(path, "w") as f:
        json.dump(obj, f)


def write_bytes(path: str, data: bytes) -> None:
    with open(path, "wb") as f:
        f.write(data)


def iso(t: dt.datetime) -> str:
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def signed_answer(signed_at: dt.datetime, expires: dt.datetime) -> dict:
    result = {"structuredContent": {"property_key": "PROP-0123456789abcdef"},
              "content": [{"type": "text", "text": "a card"}]}
    d = V.answer_digest(V.mcp_answer_body(result))
    proof = SIGNER.sign({"v": 1, "type": "l3r-open-mcp-answer/v1", "checked_at": iso(signed_at),
                         "expires": iso(expires), **d})
    proof["status"] = "SIGNED"
    result["_meta"] = {"l3r_proof": proof}
    return {"jsonrpc": "2.0", "id": 1, "result": result}


def merkle_root(leaves: list) -> bytes:
    if len(leaves) == 1:
        return leaves[0]
    k = 1
    while k * 2 < len(leaves):
        k *= 2
    return V.node_hash(merkle_root(leaves[:k]), merkle_root(leaves[k:]))


def audit_path(i: int, leaves: list) -> list:
    if len(leaves) == 1:
        return []
    k = 1
    while k * 2 < len(leaves):
        k *= 2
    if i < k:
        return audit_path(i, leaves[:k]) + [merkle_root(leaves[k:])]
    return audit_path(i - k, leaves[k:]) + [merkle_root(leaves[:k])]


class FakeHTTPS(urllib.request.BaseHandler):
    """Answers https requests from a table {url: (status, headers, body)}; anything else is a test failure."""
    handler_order = 100                 # before the real HTTPSHandler

    def __init__(self, routes):
        self.routes, self.seen = routes, []

    def https_open(self, req):
        self.seen.append(req.full_url)
        if req.full_url not in self.routes:
            raise AssertionError(f"unexpected fetch {req.full_url}")
        status, headers, body = self.routes[req.full_url]
        msg = email.message.Message()
        for k, v in headers.items():
            msg[k] = v
        r = urllib.response.addinfourl(io.BytesIO(body), msg, req.full_url, status)
        r.msg = "fake"
        return r


def fake_opener(routes, hosts=V.ALLOWED_HOSTS):
    h = FakeHTTPS(routes)
    return V.build_opener(hosts, [h]), h


class TestFile(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.data = b'{"rows": [1, 2, 3]}\n'
        self.path = os.path.join(self.dir.name, "f.json")
        with open(self.path, "wb") as f:
            f.write(self.data)
        self.sig = SIGNER.sign(file_statement(self.data))

    def tearDown(self):
        self.dir.cleanup()

    def test_valid_file_passes(self):
        st = V.verify(self.path, self.sig, SIGNER.keys_doc())
        self.assertEqual(st["sha256"], hashlib.sha256(self.data).hexdigest())

    def test_tampered_payload_fails(self):
        with open(self.path, "wb") as f:
            f.write(self.data.replace(b"3", b"4"))
        with self.assertRaisesRegex(V.Invalid, "does not match"):
            V.verify(self.path, self.sig, SIGNER.keys_doc())

    def test_tampered_statement_fails(self):
        self.sig["statement"]["bytes"] += 1
        with self.assertRaises(V.Invalid):
            V.verify(self.path, self.sig, SIGNER.keys_doc())

    def test_wrong_key_fails(self):
        with self.assertRaisesRegex(V.Invalid, "no valid signature"):
            V.verify(self.path, self.sig, OTHER.keys_doc())

    def test_revoked_key_fails(self):
        with self.assertRaises(V.Invalid):
            V.verify(self.path, self.sig, SIGNER.keys_doc(status="revoked"))

    def test_one_algorithm_missing_fails(self):
        self.sig["signatures"] = self.sig["signatures"][:1]
        with self.assertRaisesRegex(V.Invalid, "ml-dsa-65"):
            V.verify(self.path, self.sig, SIGNER.keys_doc())

    def test_cli_offline_with_local_files(self):
        keys = os.path.join(self.dir.name, "keys.json")
        sig = os.path.join(self.dir.name, "f.json.sig.json")
        write_json(keys, SIGNER.keys_doc())
        write_json(sig, self.sig)
        self.assertEqual(V.main([self.path, sig, "--keys-file", keys, "--offline"]), 0)
        write_json(keys, OTHER.keys_doc())
        self.assertEqual(V.main([self.path, sig, "--keys-file", keys, "--offline"]), 1)

    def test_cli_offline_refuses_network(self):
        sig = os.path.join(self.dir.name, "f.json.sig.json")
        write_json(sig, self.sig)
        self.assertEqual(V.main([self.path, sig, "--offline"]), 1)

    def test_file_loader_refuses_urls(self):
        with self.assertRaises(V.Invalid):
            V.load_file(V.KEYS_URL)


class TestAnswer(unittest.TestCase):
    now = dt.datetime(2026, 12, 15, 12, 0, tzinfo=dt.timezone.utc)

    def test_fresh_answer_passes(self):
        a = signed_answer(self.now - dt.timedelta(hours=1), self.now + dt.timedelta(hours=23))
        V.verify_answer(a, SIGNER.keys_doc(), now=self.now)

    def test_expired_answer_fails(self):
        a = signed_answer(self.now - dt.timedelta(days=2), self.now - dt.timedelta(days=1))
        with self.assertRaisesRegex(V.Invalid, "expired"):
            V.verify_answer(a, SIGNER.keys_doc(), now=self.now)

    def test_expiry_compared_as_time_not_text(self):
        # 09:00 at +05:00 is 04:00 UTC, before now: as text it would sort after "...T05:00:00Z" and pass
        a = signed_answer(self.now - dt.timedelta(days=1), self.now)
        a["result"]["_meta"]["l3r_proof"] = SIGNER.sign(dict(a["result"]["_meta"]["l3r_proof"]["statement"],
                                                             expires="2026-12-15T09:00:00+05:00"))
        a["result"]["_meta"]["l3r_proof"]["status"] = "SIGNED"
        with self.assertRaisesRegex(V.Invalid, "expired"):
            V.verify_answer(a, SIGNER.keys_doc(), now="2026-12-15T05:00:00Z")

    def test_at_without_timezone_fails(self):
        a = signed_answer(self.now - dt.timedelta(hours=1), self.now + dt.timedelta(hours=23))
        with self.assertRaisesRegex(V.Invalid, "timezone"):
            V.verify_answer(a, SIGNER.keys_doc(), now="2026-12-15T12:00:00")

    def test_answer_proof_is_not_a_file_signature(self):
        a = signed_answer(self.now - dt.timedelta(hours=1), self.now + dt.timedelta(hours=23))
        body = V.canonical(V.mcp_answer_body(a["result"]))
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "answer.json")
            write_bytes(path, body)
            with self.assertRaisesRegex(V.Invalid, "not a data file signature"):
                V.verify(path, a["result"]["_meta"]["l3r_proof"], SIGNER.keys_doc())

    def test_tampered_answer_fails(self):
        a = signed_answer(self.now - dt.timedelta(hours=1), self.now + dt.timedelta(hours=23))
        a["result"]["content"][0]["text"] = "another card"
        with self.assertRaisesRegex(V.Invalid, "does not match"):
            V.verify_answer(a, SIGNER.keys_doc(), now=self.now)


def with_use(doc: dict, use) -> dict:
    """A copy of a keys document with every key's "use" set (None: no use list)."""
    doc = json.loads(json.dumps(doc))
    for k in doc["keys"]:
        if use is None:
            k.pop("use", None)
        else:
            k["use"] = use
    return doc


class TestKeyUse(unittest.TestCase):
    """The answer-only key: a key whose use list is ["answers"] never verifies a data file or a log head."""

    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.data = b"a data file\n"
        self.path = os.path.join(self.dir.name, "f.json")
        write_bytes(self.path, self.data)
        self.sig = SIGNER.sign(file_statement(self.data))
        self.head = SIGNER.sign({"type": V.HEAD_TYPE, "log": "test", "tree_size": 0, "root_hash": "00" * 32,
                                 "timestamp": "2026-12-16T00:00:00Z"})
        now = dt.datetime.now(dt.timezone.utc)
        self.answer = signed_answer(now, now + dt.timedelta(days=1))

    def tearDown(self):
        self.dir.cleanup()

    def test_answer_only_key_verifies_answers(self):
        V.verify_answer(self.answer, with_use(SIGNER.keys_doc(), ["answers"]))

    def test_answer_only_key_never_verifies_a_file(self):
        with self.assertRaises(V.Invalid):
            V.verify(self.path, self.sig, with_use(SIGNER.keys_doc(), ["answers"]))

    def test_answer_only_key_never_verifies_a_log_head(self):
        with self.assertRaises(V.Invalid):
            V.verify_head(self.head, with_use(SIGNER.keys_doc(), ["answers"]))

    def test_data_key_with_all_uses_verifies_all(self):
        doc = with_use(SIGNER.keys_doc(), ["files", "log-heads", "answers"])
        V.verify(self.path, self.sig, doc)
        V.verify_head(self.head, doc)
        V.verify_answer(self.answer, doc)

    def test_key_without_a_use_list_verifies_all(self):
        doc = with_use(SIGNER.keys_doc(), None)
        V.verify(self.path, self.sig, doc)
        V.verify_answer(self.answer, doc)

    def test_malformed_use_verifies_nothing(self):
        with self.assertRaises(V.Invalid):
            V.verify_answer(self.answer, with_use(SIGNER.keys_doc(), "answers"))

    def test_old_and_new_answer_keys_verify_side_by_side(self):
        doc = with_use(SIGNER.keys_doc(), ["files", "log-heads", "answers"])
        doc["keys"] += with_use(OTHER.keys_doc(), ["answers"])["keys"]
        V.verify_answer(self.answer, doc)                          # signed by the older key
        now = dt.datetime.now(dt.timezone.utc)
        result = {"structuredContent": {"a": 1}, "content": [{"type": "text", "text": "card"}]}
        proof = OTHER.sign({"v": 1, "type": "l3r-open-mcp-answer/v1", "checked_at": iso(now),
                            "expires": iso(now + dt.timedelta(days=1)), **V.answer_digest(V.mcp_answer_body(result))})
        proof["status"] = "SIGNED"
        result["_meta"] = {"l3r_proof": proof}
        V.verify_answer(result, doc)                               # and by the answer-only key
        with self.assertRaises(V.Invalid):                         # the answer-only key signs no data file
            V.verify(self.path, OTHER.sign(file_statement(self.data)), doc)


class TestLog(unittest.TestCase):
    def setUp(self):
        self.data = b"logged file\n"
        self.sig = SIGNER.sign(file_statement(self.data, key="k/3"))
        st = self.sig["statement"]
        mine = {f: st[f] for f in V.ENTRY_FIELDS}
        mine["sig_sha256"] = hashlib.sha256(V.canonical(self.sig)).hexdigest()
        self.entries = [{"key": f"k/{i}", "sha256": "00" * 32} for i in range(3)] + [mine] + \
                       [{"key": f"k/{i}", "sha256": "00" * 32} for i in range(4, 7)]
        leaves = [V.leaf_hash(e) for e in self.entries]
        head = SIGNER.sign({"type": V.HEAD_TYPE, "log": "test", "tree_size": len(leaves),
                            "root_hash": merkle_root(leaves).hex(), "timestamp": "2026-12-15T00:00:00Z"})
        self.proof = {"head": head, "entry": mine, "index": 3, "tree_size": len(leaves),
                      "audit_path": [h.hex() for h in audit_path(3, leaves)]}

    def test_valid_inclusion_passes(self):
        V.verify_inclusion(self.proof, SIGNER.keys_doc(), self.sig["statement"], self.sig)

    def test_bad_merkle_proof_fails(self):
        p = bytearray(bytes.fromhex(self.proof["audit_path"][0]))
        p[0] ^= 1
        self.proof["audit_path"][0] = p.hex()
        with self.assertRaisesRegex(V.Invalid, "audit path"):
            V.verify_inclusion(self.proof, SIGNER.keys_doc(), self.sig["statement"], self.sig)

    def test_short_merkle_proof_fails(self):
        self.proof["audit_path"] = self.proof["audit_path"][:-1]
        with self.assertRaises(V.Invalid):
            V.verify_inclusion(self.proof, SIGNER.keys_doc(), self.sig["statement"], self.sig)

    def test_wrong_index_fails(self):
        self.proof["index"] = 2
        with self.assertRaises(V.Invalid):
            V.verify_inclusion(self.proof, SIGNER.keys_doc(), self.sig["statement"], self.sig)

    def test_malformed_hash_fails(self):
        self.proof["audit_path"][0] = "zz"
        with self.assertRaises(V.Invalid):
            V.verify_inclusion(self.proof, SIGNER.keys_doc(), self.sig["statement"], self.sig)

    def test_head_by_wrong_key_fails(self):
        with self.assertRaises(V.Invalid):
            V.verify_inclusion(self.proof, OTHER.keys_doc(), self.sig["statement"], self.sig)


class TestFetch(unittest.TestCase):
    KEYS = json.dumps(SIGNER.keys_doc()).encode()

    def test_allowed_fetch_passes(self):
        opener, h = fake_opener({V.KEYS_URL: (200, {"Content-Type": "application/json"}, self.KEYS)})
        self.assertEqual(V.fetch_json(V.KEYS_URL, opener=opener)["accept"], [SUITE])
        self.assertEqual(h.seen, [V.KEYS_URL])

    def test_disallowed_host_fails(self):
        opener, h = fake_opener({})
        for url in ("https://evil.example/keys.json",
                    "https://mcp.l3r.io.evil.example/keys.json",
                    "https://mcp.l3r.io@evil.example/keys.json",
                    "http://mcp.l3r.io/.well-known/l3r-signing-keys.json",
                    "https://mcp.l3r.io:8443/keys.json",
                    "file:///etc/passwd"):
            with self.subTest(url=url), self.assertRaises(V.FetchRefused):
                V.fetch_json(url, opener=opener)
        self.assertEqual(h.seen, [])

    def test_allow_host_widens_the_list(self):
        url = "https://mirror.example/keys.json"
        opener, _ = fake_opener({url: (200, {}, self.KEYS)}, V.ALLOWED_HOSTS + ("mirror.example",))
        V.fetch_json(url, hosts=V.ALLOWED_HOSTS + ("mirror.example",), opener=opener)

    def test_redirect_to_allowed_host_passes(self):
        to = "https://l3r.io/keys.json"
        opener, h = fake_opener({V.KEYS_URL: (302, {"Location": to}, b""), to: (200, {}, self.KEYS)})
        V.fetch_json(V.KEYS_URL, opener=opener)
        self.assertEqual(h.seen, [V.KEYS_URL, to])

    def test_redirect_to_disallowed_host_fails(self):
        for to in ("https://evil.example/keys.json", "http://mcp.l3r.io/keys.json", "//evil.example/keys.json"):
            opener, h = fake_opener({V.KEYS_URL: (302, {"Location": to}, b"")})
            with self.subTest(to=to), self.assertRaises(V.FetchRefused):
                V.fetch_json(V.KEYS_URL, opener=opener)
            self.assertEqual(h.seen, [V.KEYS_URL])

    def test_redirect_loop_fails(self):
        a, b = "https://mcp.l3r.io/a", "https://mcp.l3r.io/b"
        opener, _ = fake_opener({a: (302, {"Location": b}, b""), b: (302, {"Location": a}, b"")})
        with self.assertRaises(V.Invalid):
            V.fetch_json(a, opener=opener)

    def test_oversized_download_fails(self):
        big = b"[" + b"0," * (V.MAX_BYTES // 2) + b"0]"
        opener, _ = fake_opener({V.KEYS_URL: (200, {}, big)})
        with self.assertRaisesRegex(V.FetchRefused, "cap"):
            V.fetch_json(V.KEYS_URL, opener=opener)

    def test_oversized_content_length_fails(self):
        opener, _ = fake_opener({V.KEYS_URL: (200, {"Content-Length": str(V.MAX_BYTES + 1)}, b"{}")})
        with self.assertRaisesRegex(V.FetchRefused, "cap"):
            V.fetch_json(V.KEYS_URL, opener=opener)

    def test_cli_fetch_goes_through_the_allowlist(self):
        with tempfile.TemporaryDirectory() as d:
            data = b"x\n"
            path, sig = os.path.join(d, "f"), os.path.join(d, "f.sig.json")
            write_bytes(path, data)
            write_json(sig, SIGNER.sign(file_statement(data)))
            opener, _ = fake_opener({V.KEYS_URL: (200, {}, self.KEYS)})
            self.assertEqual(V.main([path, sig], opener=opener), 0)
            opener, _ = fake_opener({})
            self.assertEqual(V.main([path, sig, "--keys-url", "https://evil.example/k.json"], opener=opener), 1)


if __name__ == "__main__":
    unittest.main()


class TestPublishedDocs(unittest.TestCase):
    def test_no_key_placeholder_is_left(self):
        """The answer key's rows and dates are filled in before this repository's docs are published."""
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        for name in ("SECURITY.md", os.path.join("docs", "verify.md")):
            with open(os.path.join(root, name)) as f:
                text = f.read()
            for marker in ("<!-- answer-keys -->", "<!-- answer-since -->", "<!-- answer-day -->"):
                self.assertNotIn(marker, text, f"{name}: {marker} not filled in")
