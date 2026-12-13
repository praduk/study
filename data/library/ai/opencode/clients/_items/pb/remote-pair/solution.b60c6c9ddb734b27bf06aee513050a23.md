Check the remote address with `opencode service status`. Forward its actual port over SSH, for example:

```sh
ssh -L 49374:127.0.0.1:49374 my-server
```

Run `opencode pair` there and open its link locally. `opencode pair --remote` is a different choice: it enables internet access through an authenticated OpenTunnel relay.

*OpenCode V2 · [Web](https://opencode.ai/docs/cli/web/)*
