An **agent** combines a system prompt, a model preference, permissions, and display details into a named assistant profile.

## Modes

Each agent has a `mode` controlling where it may run:

| Mode | Meaning |
| --- | --- |
| `primary` | Runs as the main agent for a session. Default for a new custom agent. |
| `subagent` | Runs only in a child session, launched through the `subagent` tool. |
| `all` | Runs either as a primary agent or a subagent. |

## Built-in agents

| Agent | ID | Default mode | Role |
| --- | --- | --- | --- |
| Build | `build` | `primary` | Default coding agent; tools and access outside the workspace allowed by default, sensitive environment-file reads ask. |
| Plan | `plan` | `primary` | Explores and plans without editing normal project files; shell remains permission-controlled. |
| General | `general` | `subagent` | Research and multi-step work with broad tool access; cannot launch more subagents. |
| Explore | `explore` | `subagent` | Searches and reads code or web sources without editing files. |

Note: V2 has **no `scout` agent** (that name does not appear in the V2 docs).

## Configuration

Custom agents live under `agents` in `opencode.jsonc` or as Markdown files in `.opencode/agent/` (config search reaches every level up to the filesystem root):

```jsonc {
  "agents": {
    "reviewer": {
      "mode": "subagent",
      "description": "Reviews diffs for correctness and missing tests.",
      "model": "anthropic/claude-sonnet-5-5#high",
      "system": "Review for correctness and missing tests.",
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" }
      ]
    }
  }
}
```

Key fields:

- `description` — shown to the model that chooses which agent to launch; important for subagents.
- `model` — `provider/model` with an optional `#variant` suffix.
- `steps` — positive maximum number of model steps; on the final step OpenCode removes tools and asks for a text summary. New user input resets the allowance.
- `hidden` — removes the agent from normal listings, interactive discovery, and the subagent catalog.

A custom agent may **override a built-in agent by ID** or define a new one. The default primary agent is selected in config; the chosen default must exist, be visible, and support primary use, otherwise OpenCode falls back to `build`, then the first visible primary-capable agent. Changing the default does not change the agent stored on an existing session.

## Model inheritance

- A subagent uses its configured model, or inherits the parent session's model when none is configured.
- A session stores its selected model separately; selecting a primary agent by ID does not change that model.

## Controlling subagent use

The parent agent's `subagent` permissions control which child agents can launch:

```jsonc {
  "permissions": [
    { "action": "subagent", "resource": "*", "effect": "deny" },
    { "action": "subagent", "resource": "reviewer", "effect": "allow" }
  ]
}
```

The `subagent` tool always runs children in the background: the call returns a `sessionID` immediately and the parent receives a message when the child goes idle and after later rounds. Default nesting depth is one.

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
