Use this frontmatter and body in `.opencode/commands/audit.md`:

```md
---
agent: general
subagent: true
---
Audit $ARGUMENTS for missing error handling.
```

`true` forces a child; `false` forces the current session. If omitted, a subagent-only agent triggers a child. The child reports its result or failure to the parent.

*OpenCode V2 · [Commands](https://opencode.ai/docs/commands/)*
