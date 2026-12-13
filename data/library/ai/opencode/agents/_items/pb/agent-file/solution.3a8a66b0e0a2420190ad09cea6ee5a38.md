Create `.opencode/agents/explainer.md`:

```md
---
description: Explain unfamiliar code with a concrete example
mode: subagent
---
Trace one input from the entry point to the result.
Give file paths. Do not edit.
```

The description helps the parent select it. The body becomes its system prompt. For enforcement, set permissions as well. Global agents live in `~/.config/opencode/agents/`.

*OpenCode V2 · [Agents](https://opencode.ai/docs/agents/)*
