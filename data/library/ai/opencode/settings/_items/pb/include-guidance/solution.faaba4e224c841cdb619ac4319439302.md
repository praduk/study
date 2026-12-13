```json
{
  "$schema": "https://opencode.ai/config.json",
  "instructions": ["CHECKLIST.md", "docs/rules/*.md"]
}
```

Relative entries are searched from the workspace toward the project root. Paths, globs and HTTP(S) URLs are supported. Lists combine; missing local files are skipped.

`OPENCODE_DISABLE_PROJECT_CONFIG=1` skips project `AGENTS.md` discovery, keeps the global file and resolves relative entries against the global config directory.

*OpenCode V2 · [Instructions](https://opencode.ai/docs/instructions/)*
