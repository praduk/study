In a POSIX shell:

```sh
OPENCODE_CLI_CONFIG_CONTENT='{"animations":false}' opencode
```

Inline JSON is merged over `cli.json`. Nested objects merge; arrays and scalar values replace file values. The override wins while the variable is set.

*OpenCode V2 · [CLI settings](https://opencode.ai/docs/cli/config/)*
