> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Luau LSP

luau-lsp (by JohnnyMorganz) is a language server for Luau that gives VS Code (and other editors) Roblox-aware autocomplete, type checking, go-to-definition and hover docs.

- **Install**: VS Code extension "Luau Language Server". It downloads Roblox API types automatically.
- **Sourcemap**: it needs to know the DataModel layout. Run

```
rojo sourcemap --watch default.project.json --output sourcemap.json
```
  (the extension can run this for you).
- **Studio companion plugin**: optional plugin that sends the live Explorer tree so instances not in Rojo (the map, UI) also autocomplete.
- **CLI**: `luau-lsp analyze --sourcemap=sourcemap.json --definitions=globalTypes.d.luau src` for type checks in [[CI for Roblox Projects]].
- **Settings**: `.luaurc` sets mode (`"languageMode": "strict"`) and aliases (`"aliases": {"Shared": "src/shared"}`) for `require("@Shared/Foo")`.
- **Gotchas**:
  - Missing or stale sourcemap = everything typed as `any`.
  - Wally packages need `wally-package-types`, see [[Wally Package Manager]].
- Pairs with [[Selene Linter]] and [[StyLua Formatter]].

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Rojo]] | [[Selene Linter]] | [[StyLua Formatter]] | [[Script Editor Features]] | [[Luau Type Checking]]
