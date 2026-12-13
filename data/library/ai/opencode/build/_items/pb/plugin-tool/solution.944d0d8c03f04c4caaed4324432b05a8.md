Use `ctx.tool.transform` with a synchronous registration callback. `editor.add` supplies a name, description, input schema and `execute` function. The executor may be asynchronous.

For a protected action, await `ctx.permission.assert` with the session, agent, action and resources before doing the work. Pass `context.signal` to cancellable operations.

*OpenCode V2 · [Server plugins](https://opencode.ai/docs/build/plugins/server/)*
