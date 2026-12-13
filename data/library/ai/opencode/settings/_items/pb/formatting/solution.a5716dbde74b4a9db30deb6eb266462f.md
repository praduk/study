Formatting is off by default. Set `formatter` to `true` in application config to enable available built-ins after `write`, `edit` or `patch`.

Matching uses the final, case-sensitive extension. OpenCode tries matching formatters in registered order and stops at the first success. A custom formatter needs `extensions` and a `command`; `$FILE` expands to the absolute path.

*OpenCode V2 · [Formatters](https://opencode.ai/docs/formatters/)*
