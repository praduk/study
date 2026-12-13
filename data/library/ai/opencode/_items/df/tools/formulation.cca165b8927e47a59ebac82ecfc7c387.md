The agent chooses tools per task; you can also name a tool to force a specific approach. Each tool has a permission action and resource (see the permissions entry).

## File tools

| Tool | Purpose | Permission resource |
| --- | --- | --- |
| `read` | File or non-recursive directory listing; text reads are numbered, limited to 2,000 lines and 50 KiB per page; images (PNG/JPEG/GIF/WebP) and PDFs pass through up to 20 MiB. | `read`, normalized path |
| `glob` | Find paths by pattern; default limit 100 files, 30 s timeout. | `glob`, the pattern |
| `grep` | Search file contents; regex unless `literal: true`; default limit 100 lines. | `grep`, the **pattern** (not the search path) |
| `edit` | Replace text in an existing file; `oldString` must match exactly once unless `replaceAll`. `write` also checks this action. | `edit`, target path |
| `patch` | Multi-file add/update/move/delete via `*** Add File` sections; exposed only for supported GPT models. | `edit`, every affected path |

## Shell

`shell` runs a command in the host user's shell with the host user's filesystem, process, and network authority — use narrow permission rules. Set `workdir` instead of `cd`, `timeout` (ms; default two-minute foreground timeout), and `background: true` for long-running processes. A scanner checks each command and infers directories from it.

## Web

- `webfetch` — one HTTP(S) URL as markdown (default), text, or html; timeout up to 120 s; textual responses only.
- `websearch` — searches the selected integration; permission resource is the query.

## Interaction and automation

- `question` — pauses and presents questions to the user; permission resource `*`.
- `skill` — loads one skill by ID.
- `subagent` — starts a background child session with a subagent-mode agent; default nesting depth one.
- `generate_image` — experimental; appears while a connected provider has an image model.

## Code Mode (`execute`)

`execute` runs JavaScript so the agent can call and combine catalog tools programmatically — useful for parallel independent calls and keeping intermediate values out of model context. No direct filesystem access, imports, or timers; `fetch` provides HTTP. Denying `execute` with resource `*` removes Code Mode: the underlying tools (including MCP tools from servers not setting `codemode: false`) are then listed as direct tools, so deny those too if unwanted.

## Namespaces

- `opencode.session` — `rename`, `move` (session utilities).
- `opencode` — `worktree_create`, `worktree_list`, `worktree_remove` (`worktree_remove` uses the `edit` permission with the worktree directory as resource).
- `browser` — desktop-app browser control; a deny rule with resource `*` removes the catalog; operations do not issue individual prompts.

MCP servers add tools named `<server>_<tool>` (see the MCP entry).

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
