Expose the secret to the job using the provider’s supported variable, such as `ANTHROPIC_API_KEY`. Start a private server for that invocation:

```sh
opencode run --standalone --agent plan \
  --model anthropic/claude-sonnet-5-5 \
  "Review this checkout for regressions."
```

A background service already running elsewhere does not automatically inherit the job’s environment.

*OpenCode V2 · [CLI commands](https://opencode.ai/docs/cli/commands/) · [Connecting providers](https://opencode.ai/docs/cli/providers/)*
