The **name** selects a palette; the **mode** selects its light or dark version. `/themes` opens the picker. For example, in `cli.json`:

```json
{
  "$schema": "https://opencode.ai/v2/cli.json",
  "theme": { "name": "tokyonight", "mode": "system" }
}
```

Here `system` follows the terminal’s appearance. Use `dark` or `light` to fix the mode. The separate theme **name** `system`, when available, derives colors from the terminal.

*OpenCode V2 · [Terminal themes](https://opencode.ai/docs/cli/theme/) · [CLI settings](https://opencode.ai/docs/cli/config/)*
