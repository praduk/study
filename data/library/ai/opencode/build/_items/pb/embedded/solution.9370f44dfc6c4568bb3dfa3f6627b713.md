```ts
import { OpenCode } from "@opencode/sdk"

await using host = await OpenCode.create()
const sessions = await host.sessions.list()
```

The router runs in memory. If `await using` is unavailable, explicitly call `await host.close()` when finished, typically in `finally`. The host owns the services and registrations it starts.

*OpenCode V2 · [SDK](https://opencode.ai/docs/build/sdk/)*
