No. `codemode: false` exposes that server’s tools directly. Denying `execute` likewise removes Code Mode and exposes its underlying tools directly.

To block the tools, deny their normalized permission actions, for example `context7_*` with resource `*`. Resource listing and reading have separate permission actions.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/) · [Tools](https://opencode.ai/docs/tools/) · [Permissions](https://opencode.ai/docs/permissions/)*
