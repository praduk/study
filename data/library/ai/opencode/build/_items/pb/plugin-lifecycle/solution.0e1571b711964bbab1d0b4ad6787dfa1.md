For example, `.opencode/plugins/notice/index.ts`:

```ts
import { Plugin } from "@opencode/plugin"

export default Plugin.define({
  id: "notice",
  setup(ctx) {
    console.log(ctx.app.version)
    return () => console.log("notice unloaded")
  },
})
```

`setup` runs on load. The returned cleanup function runs on unload; use it to release subscriptions or other resources.

*OpenCode V2 · [Server plugins](https://opencode.ai/docs/build/plugins/server/)*
