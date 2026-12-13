The default permits `external_directory`. To request confirmation, include this rule in `permissions`:

```json
{
  "action": "external_directory",
  "resource": "*",
  "effect": "ask"
}
```

Paths outside both the active location and its non-root project worktree can trigger this check before the file rule. Shell directory inference is best effort; a shell runs with the host user’s authority.

*OpenCode V2 · [Permissions](https://opencode.ai/docs/permissions/)*
