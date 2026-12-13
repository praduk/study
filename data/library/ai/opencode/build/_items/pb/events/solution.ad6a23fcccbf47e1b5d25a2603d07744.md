```ts
for await (const event of client.event.subscribe()) {
  console.log(event.type)
}
```

Consumption starts a shared, lazy connection. Events are live-only. After a failure, reconnect by subscribing again and query current state to recover missed changes. Leaving the final subscription closes the connection.

*OpenCode V2 · [Client](https://opencode.ai/docs/build/client/)*
