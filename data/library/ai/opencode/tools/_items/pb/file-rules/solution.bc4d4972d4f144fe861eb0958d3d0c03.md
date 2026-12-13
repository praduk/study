`*` matches zero or more characters, including `/`; `?` matches one. Patterns match the whole value.

The base rules ask for `.env` and `.env.local`, then allow `.env.example` as an exception. Later rules can change these results. Read and edit paths expand leading `~` or `$HOME`; shell command patterns remain raw.

*OpenCode V2 · [Permissions](https://opencode.ai/docs/permissions/)*
