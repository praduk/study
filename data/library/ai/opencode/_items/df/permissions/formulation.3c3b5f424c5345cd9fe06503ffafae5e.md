## Rule format

`permissions` is **one ordered array** of rules:

```jsonc {
  "permissions": [
    { "action": "read", "resource": "*", "effect": "allow" },
    { "action": "read", "resource": "*.env", "effect": "deny" }
  ]
}
```

| Field | Meaning |
| --- | --- |
| `action` | Tool permission action (e.g. `read`, `edit`, `shell`, `websearch`, `subagent`, `skill`, `<server>_<tool>`). |
| `resource` | Value being used: a path, command, URL, query, skill ID, or agent ID. |
| `effect` | `allow`, `deny`, or `ask`. |

## Evaluation

Rules are evaluated in order and **the last match wins**; if no rule matches, OpenCode uses `ask` (prompt the client). Actions and resources use simple whole-value wildcards (`*`), so order is the precedence mechanism: put broad rules first and exceptions later.

## Behavioral changes from V1

V1 grouped effects by tool under a `permission` object; V2 flattens everything into the ordered `permissions` array. Renamed actions: `bash` → `shell`, `task` → `subagent`, and `write`/`patch` → `edit`. Also, V1 asked before accessing paths outside the project; **V2 does not** — `external_directory` is allowed by default. To restore the V1 behavior add `{ "action": "external_directory", "resource": "*", "effect": "ask" }`.

Express admin-enforced restrictions as `policies` in managed configuration, not `permissions`: overriding a setting cannot stop users from adding providers, MCP servers, agents, or plugins.

## MCP tool control

Match the normalized `<server>_<tool>` name to hide or deny tools without disconnecting a server:

```jsonc
{ "permissions": [ { "action": "context7_*", "resource": "*", "effect": "deny" } ] }
```

MCP resources are controlled through `opencode_list_mcp_resources` (resource: server name) and `opencode_read_mcp_resource` (resource: `<server>:<uri>`).

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
