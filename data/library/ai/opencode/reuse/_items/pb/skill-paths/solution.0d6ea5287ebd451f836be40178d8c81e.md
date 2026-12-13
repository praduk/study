Look in `~/.config/opencode/skills` and project `.opencode/skills` directories up to the filesystem root. Compatibility sources include `.claude/skills` and `.agents/skills` globally and in the directory tree.

Later registration wins: nearer project OpenCode sources override earlier ones, and explicit `skills` entries come later. Hidden directories and `node_modules` are skipped.

*OpenCode V2 · [Skills](https://opencode.ai/docs/skills/)*
