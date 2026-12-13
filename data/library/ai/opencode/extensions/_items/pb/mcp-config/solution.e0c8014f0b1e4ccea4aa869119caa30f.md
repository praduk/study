Set `disabled: true` on the named server in `opencode.jsonc`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "servers": {
      "context7": {
        "type": "remote",
        "url": "https://mcp.context7.com/mcp",
        "disabled": true
      }
    }
  }
}
```

Disconnecting in `/mcps` alone does not edit the configuration. To remove a server permanently, remove its definition at the source.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/)*
