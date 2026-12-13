OpenCode's application configuration lives in `opencode.jsonc` (JSON or JSONC) files. Terminal-client settings live separately in `cli.json` (see the CLI entry).

## Locations

| Scope | Path |
| --- | --- |
| System (managed, machine-wide) | macOS `/Library/Application Support/opencode`, Linux `/etc/opencode`, Windows `%ProgramData%\opencode` |
| Global (user) | `~/.config/opencode/opencode.json(c)` |
| Project | `<project>/opencode.json(c)` and/or `<project>/.opencode/opencode.json(c)` |

On macOS, MDM-deployed managed preferences (`ai.opencode.managed` domain) are also read; on Windows, the `HKLM\SOFTWARE\Policies\opencode` registry key. Managed settings have the **highest precedence** and cannot be overridden by users or projects. Settings alone cannot stop users adding providers, MCP servers, agents, or plugins; admin-enforced restrictions belong in `policies`.

## Project merge order

OpenCode searches from the current directory up to the filesystem root:

1. It first merges **direct** `opencode.json(c)` files from the farthest directory to the closest.
2. Then it merges files inside `.opencode` directories in the same order.

So **every discovered `.opencode` config overrides every direct config**, and closer files override farther ones. Non-conflicting settings are preserved. Prefer one form throughout a directory tree unless you rely on the `.opencode`-wins behavior.

Example, starting from `packages/web` (lowest → highest): `~/.config/opencode/opencode.json` → repo-root `opencode.json` → `packages/web/opencode.json` → system config.

## Schema

Set `"$schema": "https://opencode.ai/config.json"` for editor validation and autocomplete; treat it as the source of truth for available fields.

## Notable root fields

- `model` — default model in `provider/model` format. The root default currently does not retain a `#variant`; agent and command model references can select one.
- `shell` — shell used by the terminal and shell tools, e.g. `"/bin/zsh"`.
- `agents`, `providers`, `mcp.servers`, `permissions`, `keybinds`-adjacent concerns: see the dedicated entries.

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
