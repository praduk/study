No. Filesystem snapshots do not reverse external effects, processes or Git metadata. Outside Git, conversation rollback can still work, but file restoration cannot.

Snapshots use a separate local Git object store. `snapshots: false` stops future file capture without deleting earlier snapshots. Use version control or backups for durable recovery.

*OpenCode V2 · [Snapshots](https://opencode.ai/docs/snapshots/)*
