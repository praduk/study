**A** wins, assuming no higher-priority setting. All direct files merge first, then all discovered `.opencode` files. Nearer wins only within a pass.

If the web package instead sets B in `repo/packages/web/.opencode/opencode.jsonc`, both files are in the second pass and **B** wins.

*OpenCode V2 · [Configuration](https://opencode.ai/docs/config/)*
