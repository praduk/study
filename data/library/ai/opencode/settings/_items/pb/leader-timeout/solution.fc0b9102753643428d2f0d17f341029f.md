In `cli.json`, the key and the timing belong in separate objects:

```json
{
  "$schema": "https://opencode.ai/v2/cli.json",
  "keybinds": {
    "leader": "ctrl+space",
    "model.list": "<leader>m"
  },
  "leader": { "timeout": 2000 }
}
```

`leader.timeout` is in milliseconds. Other bindings using `<leader>` follow the new prefix.

*OpenCode V2 · [Keybinds](https://opencode.ai/docs/cli/keybinds/) · [CLI settings](https://opencode.ai/docs/cli/config/)*
