`protocol: "auto"` first probes for revision `2026-07-28`, then falls back to the older handshake. `"legacy"` skips the probe for servers using revisions through `2025-11-25`.

Only matching connections on the new revision can be shared. `pool` defaults to true remotely and false locally; legacy connections stay separate.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/)*
