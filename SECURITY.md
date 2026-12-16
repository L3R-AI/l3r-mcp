# Security

Report a vulnerability in the [L3R MCP server](https://mcp.l3r.io/mcp) or this repository to [security@l3r.io](mailto:security@l3r.io). Do not open a public issue.

Include what you found, how to reproduce it and what it could expose. We will acknowledge your report and keep you updated.

**Of particular interest**

- An answer with a field outside the documented response, such as an owner, contact or value
- A way past the rate limits or the one-input-per-call rule
- A way to reach data or systems beyond the published tools

Test only with your own calls, stay within the [published limits](https://mcp.l3r.io/limits), and do not access other people's data or degrade the service.

## Post-quantum protection

L3R protects data against future quantum attacks at every layer we control.

| Layer | Protection |
|---|---|
| Connections to L3R | Hybrid post-quantum encryption (X25519MLKEM768) on mcp.l3r.io. Traffic recorded today cannot be decrypted later by a quantum computer. |
| Connections from L3R to providers | Hybrid post-quantum encryption to AWS, Anthropic, OpenAI and Cloudflare, and to others as they add support |
| Published data | Every data file carries two signatures, Ed25519 and ML-DSA-65 ([FIPS 204](https://csrc.nist.gov/pubs/fips/204/final)). Check one with [scripts/l3r_verify.py](scripts/l3r_verify.py). |
| Signed answers | Each answer carries Ed25519 and ML-DSA-65 signatures. Verify a saved answer offline, as [docs/verify.md](docs/verify.md#check-a-signed-answer) shows. |
| Transparency log | Every signed file is logged in a public, append-only log at [mcp.l3r.io/.well-known/l3r-log/](https://mcp.l3r.io/.well-known/l3r-log/head.json), as [docs/verify.md](docs/verify.md#transparency-log) shows. |
| Stored data | Encrypted at rest with AES-256 |
| Certificates | Moving to post-quantum certificates as browsers adopt them |

The [public keys](https://mcp.l3r.io/.well-known/l3r-signing-keys.json) cover both files and answers.

## Production isolation

The L3R MCP server at mcp.l3r.io:

- Runs as a container on Railway, built from its own Dockerfile.
- Is built from an allowlist of files: only the server's code and the reference files it reads. No environment files are copied into the image.
- Reads its database through a dedicated role that can only select from a set of the server's own views and call three lookup functions. Every transaction is read only, with a 2 second statement timeout. On Railway the server refuses any other database role.
- Reads stored files with a storage policy that allows reading one published bundle and denies every other action.
- Its only database writes are usage and rate-limit records, through a separate role that can insert usage events and call the server's usage and limit functions, nothing else.
- Has no tool that takes a URL as input.

## Signing keys

L3R signs data files, transparency log heads and MCP answers with one hybrid key pair, Ed25519 and ML-DSA-65.

**Where the keys are published.** The public keys are served at
[mcp.l3r.io/.well-known/l3r-signing-keys.json](https://mcp.l3r.io/.well-known/l3r-signing-keys.json), over https
only. Each key's id is `l3r-<alg>-` plus the first 16 hex of the SHA-256 of its raw public key, and the verifier
rejects a key whose id does not match.

**Current keys** (active since 2026-12-09T23:39:51Z). The fingerprint is the SHA-256 of the raw public key.

| Key id | Algorithm | SHA-256 fingerprint |
|---|---|---|
| `l3r-ed25519-23e35dd97e7dc920` | Ed25519 | `23e35dd97e7dc9205c42b980fe1d972e53a9a01fc8062c8168bde2375c67d624` |
| `l3r-ml-dsa-65-3a0fba175f86ee89` | ML-DSA-65 | `3a0fba175f86ee89cf5ac96c1c142e6ba20941bc0a4f5ad1b8709823a375abe3` |

Pin them with `--kid l3r-ed25519-23e35dd97e7dc920 --kid l3r-ml-dsa-65-3a0fba175f86ee89`, or save the keys document and
use `--keys-file`.

**What the verifier enforces today.** A key marked `revoked` verifies nothing. A key whose id is not the hash of its
public key is ignored. Every algorithm in the suite must sign.

**Rotation and revocation (planned).** No rotation has happened yet. The planned procedure:

1. Publish the new keys in the keys document as `active`, beside the old ones.
2. Sign new files, heads and answers with the new keys.
3. Mark the old keys `retired`. Files they signed keep verifying.
4. If a key is compromised, mark it `revoked`, announce it here and in the release notes, and re-sign the files it signed.
5. Update the fingerprints above.
