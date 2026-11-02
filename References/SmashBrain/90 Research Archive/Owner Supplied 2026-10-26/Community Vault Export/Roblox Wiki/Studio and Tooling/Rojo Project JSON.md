> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Rojo Project JSON

`default.project.json` tells [[Rojo]] how folders on disk map onto the Roblox DataModel. Keys starting with `$` are Rojo directives; other keys are child instance names.

```json
{
  "name": "MyGame",
  "tree": {
    "$className": "DataModel",
    "ReplicatedStorage": {
      "Shared": { "$path": "src/shared" },
      "Packages": { "$path": "Packages" }
    },
    "ServerScriptService": { "Server": { "$path": "src/server" } },
    "StarterPlayer": {
      "StarterPlayerScripts": { "Client": { "$path": "src/client" } }
    },
    "Workspace": { "$properties": { "Gravity": 196.2 } }
  }
}
```
- **Directives**: `$path` (folder/file), `$className` (instance type), `$properties` (set props), `$ignoreUnknownInstances` (keep Studio-made children).
- **Meta files**: `init.meta.json` / `x.meta.json` set properties or className on a file-backed instance.
- **Multiple places**: one project file per place (e.g. `lobby.project.json`), `rojo serve lobby.project.json`.
- **Gotchas**: a service not listed is left alone; a listed one without `$ignoreUnknownInstances` can have Studio-only children removed on build.

## Links
[[Studio and Tooling]] | [[Roblox Wiki]] | [[Rojo]] | [[Wally Package Manager]] | [[Luau LSP]] | [[Places vs Experiences (Universes)]] | [[Client-Server Model]]
