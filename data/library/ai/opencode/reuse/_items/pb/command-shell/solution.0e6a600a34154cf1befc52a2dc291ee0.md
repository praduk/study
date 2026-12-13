Put this in a trusted command’s Markdown body:

```md
Which changes deserve close review?
!`git diff --stat`
```

OpenCode runs the shell block at invocation and inserts its output before submitting the prompt. Placeholders expand first. These blocks run outside the agent’s tool-approval flow, so keep untrusted arguments out of them.

*OpenCode V2 · [Commands](https://opencode.ai/docs/commands/)*
