Use `commands.<name>.template`. For example:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "commands": {
    "outline": {
      "agent": "plan",
      "template": "Outline the changes to $ARGUMENTS."
    }
  }
}
```

Model priority: explicit command model, then configured command-agent model, then active session model. In Markdown the body supplies the template.

*OpenCode V2 · [Commands](https://opencode.ai/docs/commands/)*
