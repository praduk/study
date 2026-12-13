The server has its own environment. Configure `HTTP_PROXY` and `HTTPS_PROXY` where requests run, and `NO_PROXY` for direct connections. For a managed service, use `opencode service set env` with the variable name and value, then `opencode service start`.

For a trusted private CA, `NODE_EXTRA_CA_CERTS` points to its PEM file at process startup. Foreground servers use their own environment.

*OpenCode V2 · [Network](https://opencode.ai/docs/network/)*
