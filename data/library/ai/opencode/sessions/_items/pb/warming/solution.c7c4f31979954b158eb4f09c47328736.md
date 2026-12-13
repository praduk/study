Optional **session warming** sends transient requests to preserve a provider’s short-lived cache. It is off by default. Responses are discarded; warming adds no durable messages or local tool runs.

With `warming: true`, normal timing is 90% of the cache lifetime, or four minutes if unknown, for up to 30 minutes after the latest non-warming request.

*OpenCode V2 · [Warming](https://opencode.ai/docs/warming/)*
