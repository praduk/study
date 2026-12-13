`AGENTS.md` wins in that directory. Without it OpenCode falls back to `CLAUDE.md`. The global fallback is `~/.claude/CLAUDE.md`.

`OPENCODE_DISABLE_CLAUDE_CODE_PROMPT=1` skips those fallback prompts. `OPENCODE_DISABLE_CLAUDE_CODE=1` also skips `.claude` skills. These switches are read by the server at startup.

*OpenCode V2 · [Instructions](https://opencode.ai/docs/instructions/)*
