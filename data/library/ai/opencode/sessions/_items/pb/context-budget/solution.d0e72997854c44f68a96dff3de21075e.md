At about **80,000 tokens**. The buffer is the 20,000 tokens kept free. The usable window is the input limit capped by the context limit when both are known.

`compaction.keep.tokens` instead controls how much recent conversation stays beside the summary, about 15,000 tokens by default.

*OpenCode V2 · [Compaction](https://opencode.ai/docs/compaction/)*
