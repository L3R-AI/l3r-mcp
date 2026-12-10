# Security

Report a vulnerability in the [L3R MCP server](https://mcp.l3r.io/mcp) or this repository to [security@l3r.io](mailto:security@l3r.io). Do not open a public issue.

Include what you found, how to reproduce it and what it could expose. We will acknowledge your report and keep you updated.

**Of particular interest**

- An answer with a field outside the documented response, such as an owner, contact or value
- A way past the rate limits or the one-input-per-call rule
- A way to reach data or systems beyond the published tools

Test only with your own calls, stay within the [published limits](https://mcp.l3r.io/limits), and do not access other people's data or degrade the service.

## Post-quantum protection

- **Connections** — mcp.l3r.io uses hybrid post-quantum encryption (X25519MLKEM768). Traffic recorded today cannot be decrypted later by a quantum computer.
- **Signed data** — Every data file L3R publishes carries two signatures, Ed25519 and post-quantum ML-DSA-65 (FIPS 204). Check any file with [scripts/l3r_verify.py](scripts/l3r_verify.py) against the [public keys](https://mcp.l3r.io/.well-known/l3r-signing-keys.json), as [docs/verify.md](docs/verify.md) shows.
