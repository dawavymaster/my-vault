> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau Native Code Generation

> [!success] Checked 2026-10-22
> [Native code generation](https://create.roblox.com/docs/luau/native-code-gen).

This compiles **server** Luau to machine code. The page describes server-side scripts. It does not describe client scripts. Studio can compile them too, which is how you measure.

- `--!native` on the first line compiles the script's functions, and the top-level scope when that is worth it. The top-level scope usually runs once, so it gains less than a function you call every frame.
- `@native` on one function is the better default. Putting `--!native` on every script costs compile time at server start, memory, and the place-wide cap.
- Behavior stays the same. Every Luau feature and every Roblox API still works. Some of them fall back to the interpreter. See [[Native Code Instruction Limits]].
- Annotate arguments the compiler might misread. A bare `v.X` is treated like a table. `v: Vector3` gets vector code.
- `getfenv` and `setfenv` deoptimize. So does `math.asin` with a non-number, and calling a typed function with the wrong type.
- A breakpoint disables native execution for that function. Locals in a native frame can be missing in the debugger.
- The Script Profiler marks functions that actually ran natively. If the mark is missing, it fell back. The Luau heap shows the memory as `[native]`.
- `debug.dumpcodesize()` from the command bar, in Server view, prints what is compiled, how much memory it uses, and the cap. Script memory in that report is rounded up to a page. Function sizes are exact.

## Links
[[Native Code Instruction Limits]] · [[Luau Performance Tips]] · [[Luau Type Annotations]] · [[Luau vector Type]] · [[Luau buffer Library]] · [[Script Profiler]] · [[Luau Language]]
