A custom command defines a reusable prompt template invoked as a slash command in the TUI, e.g. `/review`.

## Locations

Markdown command files are discovered under `command/` directories (and the compatibility locations the docs describe) in:

- the **project**: `.opencode/command/`, searched from the current directory up to the filesystem root, at every level;
- the **global** config directory: `~/.config/opencode/command/`;
- system configuration on managed machines.

Each Markdown file's name becomes the command name (e.g. `review.md` → `/review`); frontmatter can set description, agent, model, and related options.

## Arguments

- `$ARGUMENTS` — all arguments passed to the command.
- `$1`, `$2`, … — positional arguments.
- Quoted values keep their grouping; separate arguments with spaces.

## Shell injection

Markdown command files can embed shell execution with fenced blocks prefixed `!`:

````markdown
---
description: Summarize the current diff
---
Current git status and diff:
!`git status --short`
!`git diff --stat`
````

Shell blocks run at invocation time and their output is substituted into the prompt, so the model sees real command output rather than a request to run it.

## MCP prompts as commands

MCP server prompts become commands named `<server>:<prompt>` (with character normalization); command text fills the prompt's arguments in order, so quote values containing spaces.

## CLI

`opencode run` sends a one-shot message; commands usable from scripts depend on their definition. See the CLI entry for the `run` command and CI usage.

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
