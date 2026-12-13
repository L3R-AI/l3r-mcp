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
