> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Native Code Instruction Limits

> [!success] Checked 2026-10-22
> [Native code generation](https://create.roblox.com/docs/luau/native-code-gen).

The compiler stops and prints one of these. The function then cannot be native, or the rest of the place stops getting native code.

| Output | What it means |
|---|---|
| exceeded single code block instruction limit | One block inside the function passed **64K** instructions. Split the function. |
| exceeded function code block limit | One function passed **32K** internal blocks. Those blocks are not the same as your `if` and `for`. Simplify the control flow or split it. |
| exceeded total module instruction limit | The whole script passed **1 million** instructions. Move the big function to a script that is not `--!native`, or mark only the hot functions with `@native`. |
| internal lowering failure, or assembly lowering | The compiler cannot handle that expression yet. Split the expression. |
| Memory allocation limit reached for native code generation | The place-wide native memory cap is full. Take `--!native` off the heavy scripts so smaller ones still fit. |

Once the place-wide cap is hit, later code runs as bytecode. It does not error the game. `debug.dumpcodesize()` in Server view shows how close you are. See [[Luau Native Code Generation]].

## Links
[[Luau Native Code Generation]] · [[Script Memory Leaks]] · [[Luau Language]]
