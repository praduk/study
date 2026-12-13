In `cli.json`:

```json
{
  "$schema": "https://opencode.ai/v2/cli.json",
  "keybinds": {
    "command.palette.show": "ctrl+k",
    "app.debug": false
  }
}
```

`"none"` also disables a binding. Use an array or comma-separated string for alternatives. Check the command ID and any conflicts in the focused view; unknown IDs are ignored.

*OpenCode V2 · [Keybinds](https://opencode.ai/docs/cli/keybinds/) · [CLI settings](https://opencode.ai/docs/cli/config/)*
