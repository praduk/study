Terminal-client settings (keybinds, theme, and other client options) live in **`cli.json`** — not `opencode.json`. V1's layered `tui.json(c)` files moved to one global `cli.json` in V2 (auto-migrated).

## Keybinds

```json
{
  "keybinds": {
    "leader": "ctrl+space",
    "command.palette.show": "ctrl+k",
    "app.exit": ["ctrl+c", "ctrl+d"],
    "app.debug": false
  },
  "leader": { "timeout": 1500 }
}
```

Binding value forms:

- **string** — one key (`"ctrl+k"`), or comma-separated alternatives (`"ctrl+c,ctrl+d"`).
- **array** — alternative keys.
- **`"none"` or `false`** — disable the binding.
- **object** — event behavior: `{ "key": "ctrl+v", "preventDefault": false }`.

`leader` defaults to `ctrl+x`; `<leader>` in another binding refers to that key.

## CLI commands

Every command accepts `--help` for its full flag list (e.g. `opencode run --help`). Some server-backed commands accept `--standalone` (private server) or `--server <url>`.

- `opencode run "prompt"` — send a message and print the reply without the interactive interface.
- `opencode mcp add|list|auth|logout` — MCP management (see the MCP entry).

CI pattern: pass a provider API key as a secret and use standalone mode so the private server receives it:

```yaml
- run: opencode run --standalone --model anthropic/claude-sonnet-5-5 "Review this repository."
  env:
    ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
```

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
