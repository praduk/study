Suppose the following is the final part of the effective permissions list. What happens to `git status`, `git status --short`, and `npm test`?
```json
[
  { "action": "shell", "resource": "*", "effect": "ask" },
  { "action": "shell", "resource": "git status *", "effect": "allow" }
]
```
