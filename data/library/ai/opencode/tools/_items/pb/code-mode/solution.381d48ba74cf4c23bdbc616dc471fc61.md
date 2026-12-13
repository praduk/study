**Code Mode** runs JavaScript to call catalog tools, combine their results and return just the useful subset. For example, collect three documentation pages in parallel and return the matching option descriptions.

The runtime has `fetch` for HTTP, but no direct filesystem access, imports or timers. Nested built-in and MCP tools still enforce their permissions.

*OpenCode V2 · [Tools](https://opencode.ai/docs/tools/)*
