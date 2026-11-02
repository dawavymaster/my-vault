> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau

Luau is Roblox's scripting language: a fast, gradually typed language derived from Lua 5.1, with its own compiler, VM, type checker and optional native code generation.

- **What it is:** Lua 5.1 syntax plus extras like [[Luau Type Annotations]], [[Luau String Interpolation]], [[Luau Compound Assignment]], [[Luau continue Keyword]], [[Luau If-Expressions]] and [[Luau Generalized Iteration]].
- **Where it runs:** Script (server), LocalScript (client), and [[ModuleScripts]] (shared code). It is also open source and usable outside Roblox.
- **Sandboxed:** no file I/O, no `loadstring` on clients, limited `os` and `debug` libraries. Roblox adds globals like `game`, `workspace`, `Instance`, `task` and `Enum`.
- **Typed when you want:** default is non-strict; put `--!strict` at the top for full [[Luau Type Checking]].
- **Fast:** the interpreter is heavily optimized, and `--!native` turns on [[Luau Native Code Generation]].
- **Gotcha:** many Lua 5.2+ features (`goto`, integer subtype, `__gc`, `__close`) do not exist in Luau.

```lua
--!strict
local name: string = "Nest"
print(`Hello {name}`)
```

## Links
[[Luau Language]] - [[Luau Syntax Basics]] - [[Luau Data Types]] - [[Luau Tables]] - [[Luau Common Gotchas]] - [[Roblox Studio]] - [[Client-Server Model]] - [[Roblox Wiki]]
