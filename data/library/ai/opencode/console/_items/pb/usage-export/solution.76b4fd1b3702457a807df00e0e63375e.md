Use a service account with **Usage → Read** and its own key. Request `GET /console/api/v2/usage/export` on `https://opencode.ai`. The CSV groups usage by UTC day, member or service account, provider and model.

The Management API instead handles workspace members, tags, roles and invitations. Neither is the local OpenCode session API.

*OpenCode V2 · [Console API](https://opencode.ai/docs/console/api/) · [Usage export](https://opencode.ai/docs/console/api/usage-export/) · [Management](https://opencode.ai/docs/console/api/management/)*
