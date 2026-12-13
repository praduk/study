Use a versioned `ghcr.io/anomalyco/opencode` image and pass `serve` to the `opencode` entrypoint. A published container port requires listening beyond the container’s loopback; you can publish to host loopback only.

Persist `/root/.local/share/opencode` for sessions and `/root/.config/opencode` for configuration. Mount the project separately and set its working directory.

*OpenCode V2 · [Web](https://opencode.ai/docs/cli/web/)*
