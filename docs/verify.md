# Verifying an L3R data file

L3R signs each data file it publishes with two signatures, Ed25519 and ML-DSA-65 (FIPS 204, post-quantum).
A file is valid only when **both** signatures verify. It stays trustworthy as long as either algorithm holds.

## What you need

- The file
- Its signature, `<file>.sig.json`
- Python 3.9 or newer with `cryptography` 48 or newer (`pip install "cryptography>=48"`)
- `l3r_verify.py` (`scripts/l3r_verify.py` in this repository), one file using only the standard library and `cryptography`

## Check a file

```
python3 l3r_verify.py 2026-12-09.json 2026-12-09.json.sig.json
```

- `OK ...` (exit 0): the bytes match, and the file was signed by a current L3R key.
- `FAILED ...` (exit 1): do not trust the file.

By default the script fetches L3R's public keys from https://mcp.l3r.io/.well-known/l3r-signing-keys.json.

### Options

- `--keys PATH`: uses a copy of the keys you saved yourself.
- `--kid ID`: accepts only the key ids you name. Repeat it to accept several, for example across a key rotation.
- `--name FILE`: checks that the signature is for the file you expected.

## What it checks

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

## Rotation

- Every signature names its algorithm and key id.
- When L3R rotates keys, the old keys stay listed as `retired`. Older files still verify.
- A key marked `revoked` no longer verifies anything.
- A new suite is added to `accept` before any old suite is retired.
