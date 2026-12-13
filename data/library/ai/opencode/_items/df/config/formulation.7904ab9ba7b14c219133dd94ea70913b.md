Use `opencode.json` or `opencode.jsonc` for application settings. Start with user defaults in `~/.config/opencode/`. Merge project files in **two passes**, each from the filesystem root toward the active directory:

1. Direct `opencode.json(c)` files.
2. `.opencode/opencode.json(c)` files.

For ordinary conflicting scalar settings, later values win. Managed settings take priority over both passes. Terminal preferences live separately in `cli.json`.

Practice: @config-conflict.

*OpenCode V2 · [Configuration](https://opencode.ai/docs/config/) · [CLI settings](https://opencode.ai/docs/cli/config/)*
