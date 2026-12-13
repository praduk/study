Use `{env:NAME}` or `{file:./path}` inside a JSON string. For example, `"{env:OPENCODE_MODEL}"` inserts the server’s environment value. Relative file paths start beside the config file; absolute and `~/` paths also work.

An unset variable or missing file becomes an empty string. A shell-style `$NAME` is not the substitution syntax.

*OpenCode V2 · [Configuration](https://opencode.ai/docs/config/)*
