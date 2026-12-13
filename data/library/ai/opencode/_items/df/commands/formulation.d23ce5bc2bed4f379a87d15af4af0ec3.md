A **custom command** expands a prompt template when you invoke it. Put this line in `.opencode/commands/check-tests.md`:

```md
Find missing tests for $ARGUMENTS. Give one example.
```

Calling `/check-tests src/cache.ts` submits the prompt with `src/cache.ts` in place of `$ARGUMENTS`. The filename supplies the name; the body supplies the template.

Practice: @command-args · @command-shell.

*OpenCode V2 · [Commands](https://opencode.ai/docs/commands/)*
