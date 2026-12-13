Provide `OPENCODE_PASSWORD` securely to both `opencode serve` and the client using `--server`. Otherwise the foreground server generates a password on each start.

Direct HTTP Basic authentication uses username `opencode`. The managed service has its own password configuration. Keep remote transport protected, for example with an SSH tunnel.

*OpenCode V2 · [Web](https://opencode.ai/docs/cli/web/)*
