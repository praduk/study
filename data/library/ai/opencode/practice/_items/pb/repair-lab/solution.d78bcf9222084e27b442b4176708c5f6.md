1. In Plan, ask for the relevant parser and a minimal test for both inputs.
2. Switch to Build. Ask for the regression test first and inspect the expected failure.
3. Ask for the smallest fix and a rerun of the same test.
4. Use `/diff` to check scope and `!git status --short` to check paths.

**Success:** the empty case now fails validation and `Ada` still succeeds.

*OpenCode V2 · [Agents](https://opencode.ai/docs/agents/) · [TUI](https://opencode.ai/docs/cli/tui/) · [Keybinds](https://opencode.ai/docs/cli/keybinds/) · [Snapshots](https://opencode.ai/docs/snapshots/)*
