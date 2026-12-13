Use `--` to end OpenCode’s options. For example, with an installed `docs-server` executable:

```sh
opencode mcp add docs --global -- docs-server --stdio
```

The local transport uses standard input and output. In config, `command` is an array, `cwd` selects the process directory and `environment` supplies extra variables.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/) · [CLI commands](https://opencode.ai/docs/cli/commands/)*
