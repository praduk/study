Under the parent’s `permissions`, deny the broad case first and then allow the exception:

```json
[
  { "action": "subagent", "resource": "*", "effect": "deny" },
  { "action": "subagent", "resource": "explore", "effect": "allow" }
]
```

Default `experimental.subagent_depth` is one. A child cannot launch another child at that depth. General also has its own denial.

*OpenCode V2 · [Agents](https://opencode.ai/docs/agents/) · [Configuration](https://opencode.ai/docs/config/)*
