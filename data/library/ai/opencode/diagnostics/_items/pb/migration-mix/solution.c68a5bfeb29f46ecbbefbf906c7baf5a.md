Supported V1 and V2 top-level fields may coexist. A valid native V2 value wins a direct conflict regardless of key order. Keep each agent, provider, command and model entirely in one format. Mixed members are recognized within `mcp`, `compaction` and `experimental`.

V1 plugin code needs porting to a V2 definition with `id` and `setup(ctx)`. Server clients also need the V2 contract.

*OpenCode V2 · [V1 migration](https://opencode.ai/docs/migrate-v1/) · [Plugin migration](https://opencode.ai/docs/build/plugins/migrate-v1/)*
