> Create a worktree named `search-fix` and move this session to its directory. Once the move takes effect, report the working directory.

`worktree_create` returns a directory. `opencode.session.move` switches at a safe boundary, so checks depending on the new directory belong in a later call.

*OpenCode V2 · [Tools](https://opencode.ai/docs/tools/)*
