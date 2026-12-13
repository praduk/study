Set the root `model` in `opencode.jsonc`, for example:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "anthropic/claude-sonnet-5-5"
}
```

An existing session’s selection takes priority. `/models` changes that session without rewriting the file. If the configured default is unavailable, OpenCode falls back to an available supported model.

*OpenCode V2 · [Models](https://opencode.ai/docs/models/) · [Configuration](https://opencode.ai/docs/config/)*
