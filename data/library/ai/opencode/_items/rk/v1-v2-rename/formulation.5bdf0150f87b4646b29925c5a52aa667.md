V2 has three intentional breaking changes; other supported V1 functionality is intended to remain compatible (config locations are shared).

## Renamed fields and actions

| V1 | V2 |
| --- | --- |
| `permission` (grouped per tool) | `permissions` (one ordered array, last match wins) |
| `bash` permission action | `shell` |
| `task` permission action | `subagent` |
| `write`/`patch` permission actions | `edit` |
| `agent` map | `agents` |
| `prompt` (agent field) | `system` |
| `disable` (agent field) | `disabled` |
| `variant` (agent field) | `#variant` suffix on the model reference |
| `maxSteps` | `steps` |
| `snapshot` | `snapshots` |
| layered `tui.json(c)` | one global `cli.json` (auto-migrated) |

## Behavior changes

- V1 asked before accessing paths outside the project; V2 allows `external_directory` by default (add an `ask` rule to restore V1 behavior).
- Todos are off by default in V2 (experimental flag to enable).
- Agent `request.body` is preserved but not sent to the model — set `temperature`/`top_p` on a model variant instead.
- V1 plugin implementations do not run in V2; integrations calling the server API need porting.
- Mixing formats: recognized within `mcp`, `compaction`, `experimental` only; keep each nested agent/provider/command/model entry entirely in one format. When both forms set the same canonical value, a valid native V2 value wins regardless of key order.

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
