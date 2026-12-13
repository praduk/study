OpenCode loads `AGENTS.md` files as standing instructions for the model.

## Discovery and layering

OpenCode finds instruction files from the current directory up to the project root, e.g. starting in `packages/web`:

```text
~/.config/opencode/AGENTS.md      # global
packages/web/AGENTS.md
packages/AGENTS.md
AGENTS.md                        # project root
```

OpenCode **combines** the files and does not resolve conflicts between them. Keep guidance that applies everywhere in the global file; put repository-wide guidance at the project root and more specific guidance closer to the code it covers.

If the workspace is outside the project root, only the global file is loaded. Set `OPENCODE_DISABLE_PROJECT_CONFIG=1` to skip project `AGENTS.md` discovery without disabling the global file.

## CLAUDE.md fallback

In any directory without an `AGENTS.md`, OpenCode reads `CLAUDE.md` instead; without a global `~/.config/opencode/AGENTS.md`, it reads `~/.claude/CLAUDE.md`. A directory's `AGENTS.md` always wins over its `CLAUDE.md` (so a symlink between the two loads once).

Environment switches:

- `OPENCODE_DISABLE_CLAUDE_CODE_PROMPT=1` skips every `CLAUDE.md`.
- `OPENCODE_DISABLE_CLAUDE_CODE=1` also skips `.claude` skills.

The server reads these when it starts; for the background service, persist them with `opencode service set env`.

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
