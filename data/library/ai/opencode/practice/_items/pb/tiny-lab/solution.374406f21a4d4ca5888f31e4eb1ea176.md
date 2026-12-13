Ask Build: “In `@greet.py`, change only the comma after Hello to a colon.” Select the file through the composer’s `@` picker.

Run `!python greet.py`. Expect `Hello: Ada`. In `/diff` choose **Last turn** and verify the only changed line is now `print("Hello: Ada")`. The output checks behavior; the diff checks scope.

*OpenCode V2 · [TUI](https://opencode.ai/docs/cli/tui/) · [Keybinds](https://opencode.ai/docs/cli/keybinds/)*
