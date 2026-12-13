Use `providers` in `opencode.jsonc`. Replace this illustrative URL and model ID with the ones the service supplies:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "acme": {
      "name": "Acme",
      "env": ["ACME_API_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://llm.acme.example/v1" },
      "models": { "coder": { "name": "Coder" } }
    }
  }
}
```

The selector ID is `acme/coder`. `env` lists credential variable names in order; `package` selects the runtime.

*OpenCode V2 · [Providers](https://opencode.ai/docs/providers/)*
