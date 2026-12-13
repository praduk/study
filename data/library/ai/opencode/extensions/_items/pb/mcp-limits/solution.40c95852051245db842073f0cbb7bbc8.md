Use `mcp.timeout` for defaults and a server’s `timeout` for matching overrides. Values are positive milliseconds.

- `startup` — connect and initialize; default 30 seconds.
- `catalog` — list capabilities; default 30 seconds.
- `execution` — run tools or fetch prompts and resources; default 12 hours.

Changing `execution` will not help a slow handshake.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/)*
