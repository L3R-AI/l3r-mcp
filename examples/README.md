# Examples

Each example calls the live server at `https://mcp.l3r.io/mcp`. Set `L3R_MCP_URL` to use another endpoint.

| Example | Run |
|---|---|
| [Python](python/lookup.py), official MCP Python SDK | `pip install "mcp>=1.30,<2"`, then `python python/lookup.py "401 Congress Ave, Austin, TX 78701"` |
| [TypeScript](typescript/lookup.ts), MCP TypeScript SDK | `cd typescript && npm install && npm start -- "401 Congress Ave, Austin, TX 78701"` |
| [curl](curl/examples.sh), raw JSON-RPC | `sh curl/examples.sh` |

Each calls `lookup_property`, `zoning_for_property` and `nearby_for_property` for one address; Python and curl also call `census_for_area`. MIT licensed.

A result's text block is a Markdown card; `structuredContent` is the JSON answer in the
[tools reference](../docs/tools.md). Show the card (or the answer's `attribution`) wherever you show the result.
