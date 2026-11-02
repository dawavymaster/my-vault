> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Selene Linter

Selene is a fast linter for Lua and Luau that catches bugs and bad patterns Studio misses. It knows the Roblox API through its `roblox` standard library.

- **Config** `selene.toml`:

```toml
std = "roblox"

[lints]
shadowing = "allow"
unused_variable = "warn"
```
- **Run**: `selene src` lints the folder; non-zero exit on errors, so it works in [[CI for Roblox Projects]].
- **Catches**: unused variables, shadowing, `==` comparisons with NaN-like mistakes, deprecated globals, empty if blocks, almost-swapped assignments, incorrect standard library calls.
- **Disable inline**: `-- selene: allow(unused_variable)` above the line.
- **Editor**: VS Code "Selene" extension shows warnings as you type.
- **Gotchas**:
  - Selene isn't a type checker; pair it with [[Luau LSP]] for types.
  - Custom globals (like a framework) need a custom std file or they'll show as undefined.
  - Run `selene generate-roblox-std` to refresh the Roblox API definitions when needed.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[StyLua Formatter]] | [[Luau LSP]] | [[Script Analysis Window]] | [[CI for Roblox Projects]] | [[Rokit and Aftman Toolchain Managers]]
