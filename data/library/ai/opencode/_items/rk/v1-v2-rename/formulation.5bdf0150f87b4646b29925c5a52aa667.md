V2 reads supported V1 project definitions and normalizes them in memory. Converting every config file is optional. Check three boundaries first:

- **Terminal settings** moved to one global `cli.json`.
- **Plugins** use a new API.
- **Server integrations** need the V2 API contract.

Keep a copy of V1 files because both versions use the same configuration locations.

Practice: @permission-migration · @agent-migration · @terminal-migration.

*OpenCode V2 · [V1 migration](https://opencode.ai/docs/migrate-v1/) · [CLI settings](https://opencode.ai/docs/cli/config/)*
