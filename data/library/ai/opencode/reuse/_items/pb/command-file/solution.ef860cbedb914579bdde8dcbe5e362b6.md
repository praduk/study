Create `.opencode/commands/team/check.md`:

```md
---
description: Check a module for missing tests
agent: plan
---
Find the least-tested branch in $ARGUMENTS.
Propose a test with an input and expected output.
```

Nested folders become part of the command name. For a personal command use `~/.config/opencode/commands/`. Prefer plural `commands/` for new files.

*OpenCode V2 · [Commands](https://opencode.ai/docs/commands/)*
