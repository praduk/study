A pre-registered `oauth.client_id` takes priority. Otherwise OpenCode tries a supported Client ID Metadata Document, then dynamic registration. A custom redirect URI rules out the metadata-document path.

Only for a header-only service, use `oauth: false` and the required `headers` with an environment substitution such as `{env:MCP_API_KEY}`.

*OpenCode V2 · [MCP servers](https://opencode.ai/docs/mcp-servers/)*
