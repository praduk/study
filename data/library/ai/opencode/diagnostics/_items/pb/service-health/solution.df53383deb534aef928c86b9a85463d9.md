```sh
opencode service status
opencode api get /api/info
```

The first checks registered service status. The second tests the API and can start a service if necessary. If the service is stuck or unhealthy, use `opencode service restart`. For configuration changes use `opencode reload`.

*OpenCode V2 · [Troubleshooting](https://opencode.ai/docs/troubleshooting/) · [CLI commands](https://opencode.ai/docs/cli/commands/)*
