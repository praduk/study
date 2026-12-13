Copy the final callback URL from the address bar into OpenCode’s waiting sign-in prompt. Check `opencode mcp list` afterward.

Remote MCP uses OAuth by default with PKCE and token refresh. In your own interactive shell, `opencode mcp auth sentry` starts sign-in for the example server `sentry`. `opencode mcp logout sentry` removes stored credentials, keeping the configuration.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/)*
