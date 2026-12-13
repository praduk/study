Choose a theme in the TUI with `Ctrl+P` → **Open settings** → **Theme**, or set it directly in the global CLI config:

```json title="~/.config/opencode/cli.json"
{
  "theme": {
    "name": "tokyonight",
    "mode": "system"
  }
}
```

**Themes belong to the terminal client: put theme selection in `cli.json`, not `opencode.json`.**

Modes:

| Value | Behavior |
| --- | --- |
| `system` | Follows the terminal's light/dark appearance. |
| `dark` | Always the dark theme. |
| `light` | Always the light theme. |

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
