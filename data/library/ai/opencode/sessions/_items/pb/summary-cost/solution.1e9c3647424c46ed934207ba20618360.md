OpenCode can prepare a summary in advance. A request that produces an unused summary still consumes tokens. Set `compaction.background` to `false` to wait until compaction is needed.

This differs from `compaction.auto: false`, which disables automatic compaction. Manual compaction remains available.

*OpenCode V2 · [Compaction](https://opencode.ai/docs/compaction/)*
