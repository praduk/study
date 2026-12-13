Use `@opencode/sdk/workerd`. It uses the Durable Object’s SQLite storage, persists events for recovery and replaces unavailable local process and filesystem services.

Hold one host per object instance rather than creating one per request. The platform can evict an object without running cleanup.

*OpenCode V2 · [Cloudflare](https://opencode.ai/docs/build/sdk/cloudflare/)*
