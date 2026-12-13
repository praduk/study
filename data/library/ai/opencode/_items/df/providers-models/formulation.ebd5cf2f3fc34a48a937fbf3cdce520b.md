## Selecting models

- `/models` in the TUI lists models from models.dev, provider integrations, and configuration. The selector only shows **enabled** models whose provider is available in the **current project** — credentials and configuration from another project do not carry over automatically.
- `opencode run --model provider/model "..."` chooses a model for one command-line run without changing the configured default.
- Agents and commands can each set their own model, using `provider/model` with an optional `#variant` suffix (e.g. `anthropic/claude-sonnet-5-5#high`).
- Root config `model` sets the session default but currently does not retain a `#variant`.

## Connecting providers

Run `/connect`, choose a provider, enter credentials, then `/models`. Notable flows in the docs: OpenCode Go subscription; ChatGPT Plus/Pro sign-in (usage counts against the plan; OpenCode caps context below the model's real limit by default — disable with `"plugins": ["-opencode.provider.openai-context-caps"]`); Claude Agent (requires Claude Code 2.1.248+, sign in with `claude auth login`; effort levels are variants like `claude-agent/opus#high`); Google AI Ultra plan sign-in (pilot; Google logs prompts for model improvement) or a Gemini API key.

## Custom providers

When an API is not in the catalog, define an OpenAI-compatible provider under `providers` in config. The object is keyed by the provider ID used in model references (`acme/qwen3-coder`):

```jsonc
{
  "providers": {
    "acme": {
      "name": "Acme",
      "env": ["ACME_API_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://llm.acme.example/v1" },
      "models": { "qwen3-coder": { "name": "Qwen 3 Coder" } }
    }
  }
}
```

| Field | Purpose |
| --- | --- |
| `env` | Ordered environment variable names that can provide the credential. |
| `package` | Provider runtime package. |
| `settings` | Provider package options (e.g. `baseURL`). |
| `models` | Models to add or override for this provider. |

Provider/model `settings.cache.warming` overrides top-level warming; a model setting overrides the provider setting.

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
