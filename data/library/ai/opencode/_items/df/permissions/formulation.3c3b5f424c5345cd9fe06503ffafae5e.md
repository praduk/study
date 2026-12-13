Each rule in `permissions` names an **action** (such as `shell`), a **resource** (the command being checked) and an **effect** (`allow`, `ask` or `deny`).

The **last matching rule** decides that resource. With no match the result is `ask`, although the built-in rules already cover many actions. Put exceptions after broad rules.

Practice: @permission-order · @approval.

*OpenCode V2 · [Permissions](https://opencode.ai/docs/permissions/)*
