# Verifying L3R data and answers

L3R signs each data file it publishes, and every answer from its MCP server, with two signatures, Ed25519 and ML-DSA-65 (FIPS 204, post-quantum).
A file is valid only when **both** signatures verify. It stays trustworthy as long as either algorithm holds.

## What you need

- The file
- Its signature, `<file>.sig.json`
- Python 3.9 or newer with `cryptography` 48 or newer
- `l3r_verify.py` (`scripts/l3r_verify.py` in this repository, MIT licensed), one file using only the standard library and `cryptography`

Install the pinned dependency (exact versions with hashes, Python 3.11 or newer):

```
pip install --require-hashes -r scripts/requirements-verify.txt
```

On Python 3.9 or 3.10, use `pip install "cryptography>=48"`.

## Check a file

```
python3 l3r_verify.py 2026-12-09.json 2026-12-09.json.sig.json
```

- `OK ...` (exit 0): the bytes match, and the file was signed by a current L3R key.
- `FAILED ...` (exit 1): do not trust the file.

By default the script fetches L3R's public keys from https://mcp.l3r.io/.well-known/l3r-signing-keys.json.

### Options

- `--keys-file PATH` uses a copy of the keys you saved yourself (`--keys PATH` still works).
- `--keys-url URL` fetches the keys from another allowed URL.
- `--kid ID` accepts only the key ids you name. Repeat it to accept several, for example across a key rotation.
- `--name FILE` checks that the signature is for the file you expected.
- `--offline` never uses the network. Give `--keys-file` and saved proofs.

### Network

- Files you name (the file, its signature, `--answer`, `--keys-file`, `--log-proof`, `--consistency`, `--proof`) are only read from disk.
- `--keys-url` and `--log` are only fetched.
- Fetches use https only, to `mcp.l3r.io` or `l3r.io`. `--allow-host HOST` adds a host.
- Every redirect is checked against the same list.
- A response is capped at 5 MB (`--max-bytes`), with a 20 second timeout (`--timeout`).

## Check a signed answer

Every answer from the L3R MCP server carries a signed proof in its result `_meta`, under `l3r_proof`. The proof holds
the SHA-256 and SHA3-256 of the answer's structured content and text, the time it was signed, and Ed25519 and
ML-DSA-65 signatures with their key ids.

Save the `tools/call` response (or just its `result`) as JSON and check it offline.

```
python3 l3r_verify.py --answer result.json
```

- `OK ...` (exit 0): the answer is exactly what L3R signed.
- `FAILED ...` (exit 1): the answer was changed, or the proof does not verify.

A proof expires a day after it is signed. To check an older answer, give the time you received it with
`--at 2026-12-11T02:46:05Z`. The time needs a timezone (`Z` or an offset).

The proof covers the structured content and the text of the card. Images and the rest of `_meta` are not covered.
Both signatures must verify, so an answer stays trustworthy as long as either algorithm holds.

The MCP server signs answers with its own answer key, whose `use` list is `answers` only. Answers signed before
2026-12-16 carry the data key's ids. Both verify with the published keys, and `--kid` takes either pair. See
[SECURITY.md](../SECURITY.md#signing-keys) for the key ids.

### Key use

Each key in the keys document has a `use` list: `files` (data files), `log-heads` (transparency log heads) and
`answers`. The script checks a file only with `files` keys, a log head only with `log-heads` keys and an answer only
with `answers` keys. A key with no `use` list counts for all three.

## Transparency log

L3R keeps a public, append-only log of every data file it signs, in the style of Certificate Transparency
([RFC 6962](https://www.rfc-editor.org/rfc/rfc6962)). Each entry records the file's key, its SHA-256 and SHA3-256,
its size, when it was written and the hash of its signature. After each publish run L3R signs the log's tree head
(`type` `l3r-log-head/v1`, `log`, `tree_size`, `root_hash`, `timestamp`) with Ed25519 and ML-DSA-65.

Leaf hash is `SHA-256(0x00 || canonical entry)`; node hash is `SHA-256(0x01 || left || right)`
([RFC 9162](https://www.rfc-editor.org/rfc/rfc9162) section 2.1).

The log is served read-only at https://mcp.l3r.io/.well-known/l3r-log/

- `head.json` — the current signed head
- `heads/<size>.json` — a past signed head
- `entries?start=&count=` — the entries
- `inclusion?key=` — the proof that a file is in the log
- `consistency?first=&second=` — the proof that a later log extends an earlier one

Check a file is logged.

```
python3 l3r_verify.py FILE FILE.sig.json --log
```

With an inclusion proof you saved, use `--log-proof PROOF.json` instead. The script checks the head's signatures,
that the entry names this file's hashes and this signature's hash, and that the audit path leads to the head's root.

Save a head, and later check that nothing in it was changed or removed.

```
python3 l3r_verify.py --consistency saved_head.json
```

## What is checked

The `.sig.json` file holds a statement and the signatures over it. The statement records:

- the file's key
- its SHA-256 and SHA3-256
- its size in bytes
- when it was written
- the signature suite
- the signer key ids

The script then checks four things:

1. The file's hashes and size match the statement.
2. The suite (`sig/2026-12`) is listed under `accept` in the keys document.
3. Every algorithm the suite names has a valid signature over the statement's canonical JSON (sorted keys, no spaces,
   UTF-8). The ML-DSA signature uses the context `l3r-provenance-v1`.
4. Each signing key is listed in the keys document, is not revoked, and its id is the SHA-256 of its public key.

## Tests

The tests in `tests/` check that tampered files, wrong keys, expired answers, bad Merkle proofs, other hosts, redirects
to other hosts and oversized downloads all fail. They use no network.

```
python3 -m unittest discover -s tests
```

## Rotation

- Every signature names its algorithm and key id.
- When L3R rotates keys, the old keys stay listed as `retired`. Older files still verify.
- A key marked `revoked` no longer verifies anything.
- A new suite is added to `accept` before any old suite is retired.
- See [SECURITY.md](../SECURITY.md#signing-keys) for the published keys and their fingerprints.
