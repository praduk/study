Set `default_agent` in `opencode.jsonc`:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "default_agent": "plan"
}
```

The default applies when a session has not chosen an agent. A missing, hidden or non-primary default falls back to Build, then the first visible primary-capable agent.

*OpenCode V2 · [Agents](https://opencode.ai/docs/agents/) · [Configuration](https://opencode.ai/docs/config/)*
