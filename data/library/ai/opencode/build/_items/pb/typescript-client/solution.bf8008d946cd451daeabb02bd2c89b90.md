Pass the created session’s `id` as `sessionID`:

```ts
const session = await client.session.create({
  location: { directory: "/workspace" },
})
await client.session.prompt({
  sessionID: session.id,
  text: "Where are the tests?",
})
```

Create `client` with `OpenCode.make` from `@opencode/client`, supplying the server’s `baseUrl` and required headers. The directory must exist on the server.

*OpenCode V2 · [Client](https://opencode.ai/docs/build/client/)*
