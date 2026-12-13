Choose Plan and ask:

```text
Start at @study.py#6-9. Trace --check-data to the store.
Give paths and function names. Do not edit.
```

Check the result against the source: `study.py` calls `main` from `study_app/cli.py`. Its `--check-data` branch calls `_check_data`, which invokes `LibraryStore.check_data()` in `study_app/store.py`.

*OpenCode V2 · [TUI](https://opencode.ai/docs/cli/tui/) · [Agents](https://opencode.ai/docs/agents/)*
