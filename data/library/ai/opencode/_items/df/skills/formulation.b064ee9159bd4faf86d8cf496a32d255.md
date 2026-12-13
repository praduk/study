A **skill** is a folder of task instructions the agent loads on demand — task knowledge, not a new executable tool. The `skill` tool loads one skill's instructions and bundled resources into the conversation; the ID must be in the advertised skill list or explicitly named by the user.

## Form

Each source can contain either form:

```text
skills/
├── review.md            # a single Markdown file at the source root
└── git-release/
    └── SKILL.md         # a folder named exactly with a SKILL.md inside
```

- Markdown files must be at the **source root** (e.g. `skills/review.md`).
- Files named exactly `SKILL.md` may sit in a **grouping directory**; the directory name is the skill name.
- Paths written inside the skill are relative to the directory containing `SKILL.md`; the directory form gives supporting files a private base directory.
- Frontmatter supplies the skill name and description the model uses to decide when to load it.

## Discovery

| Scope | Sources |
| --- | --- |
| Global | `~/.config/opencode/skills` |
| Global compatibility | `~/.claude/skills`, `~/.agents/skills` |
| Project | `.opencode/skills` |
| Project compatibility | `.claude/skills`, `.agents/skills` |

For project sources, OpenCode searches from the current directory to the filesystem root and includes matching directories at every level.

## Permissions

The `skill` tool's permission action is `skill` with the skill ID as its resource. Skills add instructions; they do not bypass tool permission checks.

OpenCode V2 official documentation (opencode.ai/docs), inspected 2026-12-13.
