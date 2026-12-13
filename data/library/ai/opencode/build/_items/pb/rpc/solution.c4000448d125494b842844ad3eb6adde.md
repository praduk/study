Define plugin RPC with `Rpc.define` in the `./rpc` part. Declare input and output schemas for each method, expected errors and event payloads. The server implements the methods; plugins or clients call them.

A method with nothing to return still returns `{}` with an empty-object schema. `undefined` fails output validation.

*OpenCode V2 · [Plugin RPC](https://opencode.ai/docs/build/plugins/rpc/) · [Effect RPC](https://opencode.ai/docs/build/plugins/effect/rpc/)*
