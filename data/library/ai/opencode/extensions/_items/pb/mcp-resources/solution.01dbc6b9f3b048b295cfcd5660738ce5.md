`opencode_list_mcp_resources` checks the **server name**. `opencode_read_mcp_resource` checks **`<server>:<uri>`**, so `docs:*` covers reads from `docs`.

The model-facing operations are `list_mcp_resources` and `read_mcp_resource`. Listing available resources does not by itself fetch their contents.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/)*
