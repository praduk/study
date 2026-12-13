```sh
opencode service set cors https://app.example.com
opencode service start
```

Use the exact origin, including the port if applicable, without a path or trailing slash. For a foreground server, use `serve --cors` instead. CORS neither changes the listening address nor replaces authentication.

*OpenCode V2 · [Troubleshooting](https://opencode.ai/docs/troubleshooting/) · [Web](https://opencode.ai/docs/cli/web/)*
