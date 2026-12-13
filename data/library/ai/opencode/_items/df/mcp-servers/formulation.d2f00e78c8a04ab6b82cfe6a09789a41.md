OpenCode connects to Model Context Protocol servers and exposes their tools, prompts, resources, and instructions. MCP tools consume model context, so add only the servers you need.

## Configuration shape

Servers are named under `mcp.servers` (V2 does not place server names directly under `mcp`):

```jsonc
{
  "mcp": {
    "servers": {
      "my-server": { "type": "local", "command": ["npx", "-y", "example-mcp-server"] }
    }
  }
}
```

Servers connect automatically; use `disabled: true` (there is no `enabled` field) to keep one configured without connecting. **A higher-precedence project config replaces the entire server object of the same name** — use different names for separate connections/accounts, or repeat every required field in the override.

## Local vs remote

- **Local**: OpenCode starts a command over stdio. Fields: `type: "local"`, `command` (required), plus optional `cwd`, `environment`, `disabled`, `codemode`, `timeout`, `protocol`, `pool`. Environment substitution uses `{env:NAME}`; shell `$NAME` is **not** expanded in JSON strings.
- **Remote**: MCP Streamable HTTP transport, requires an absolute `url`. Optional `headers`, `oauth` (`false` disables), `disabled`, `codemode`, `timeout`, `protocol`, `pool`. Remote `pool` defaults to `true`; local `pool` defaults to `false`.

Store secrets in environment variables (`{env:...}`), not in the file.

## CLI

```sh
opencode mcp add context7 --url https://mcp.context7.com/mcp   # remote, project
opencode mcp add context7 --global --url https://mcp.context7.com/mcp
opencode mcp add everything -- npx -y @modelcontextprotocol/server-everything  # local, after `--`
opencode mcp list          # connection state from any project
opencode mcp auth sentry   # OAuth sign-in flow; without a name, picks from OAuth-capable servers
opencode mcp logout sentry # remove stored credentials
```

Remote servers use OAuth by default (PKCE, token refresh; credentials stored outside project config). Client identification: pre-registered `oauth.client_id` > CIMD > dynamic client registration (RFC 7591). Over SSH/in a container, paste the callback URL from the browser back into the sign-in prompt.

## Naming and Code Mode

Tools are named `<server>_<tool>` with characters outside letters/numbers/`_`/`-` replaced by `_` (`resolve.library/id` on server `context 7` → `context_7_resolve_library_id`). MCP prompts become commands `/server:prompt`. Under default Code Mode (`codemode: true`), tools are grouped as `tools.<server>.<tool>`; set `codemode: false` to expose a server's tools on the native tool list.

## Timeouts and protocol

`mcp.timeout` sets defaults (`startup` 30 s, `catalog` 30 s, `execution` 12 hours); a server's `timeout` overrides matching defaults. `protocol`: `auto` (default; probes for the 2026-07-28 revision, falls back to `legacy`), `legacy` (initialize handshake, up to 2025-11-25), or `2026-07-28`. Set `legacy` for servers you know predate the new revision to avoid the probe.

Server instructions returned at initialization are added to the system prompt; session calls carry `params._meta["ai.opencode/sessionID"]` as opaque correlation metadata (not an auth token).

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
