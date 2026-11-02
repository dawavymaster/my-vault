---
title: "Rojo build and serve for a partially managed SMASH"
tags: [tools, rojo, toolchain, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Rojo build and serve for a partially managed SMASH

## Purpose
Decide how Rojo could fit a game that is edited live in Studio by several agents and has 1100+ scripts, many created by installers. Then give the commands for the parts that are safe today. Converting SMASH to a fully file-managed project is **not** proposed.

## Mechanism
Rojo maps a folder tree to Roblox instances through a `*.project.json`:
- folders become Folders;
- `*.server.lua(u)` becomes a Script;
- `*.client.lua(u)` becomes a LocalScript;
- other `.lua(u)` files become ModuleScripts;
- an `init.*` file turns its parent folder into that script;
- `.rbxm`/`.rbxmx` are models, `.json`/`.toml` become modules, `.csv` becomes a LocalizationTable;
- `*.model.json` and `*.meta.json` describe extra instances or properties.

The commands are:
- `rojo build` writes a `.rbxl` or `.rbxm`;
- `rojo serve` plus the Studio plugin live-syncs file changes;
- `rojo sourcemap` emits a JSON map for luau-lsp;
- `rojo syncback` pulls a Roblox file back into files ([24](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md));
- `rojo upload` builds and uploads.

The documented limits: some properties can't live-sync (binary data such as Terrain and CSG, `MeshPart.MeshId`, `HttpService.HttpEnabled`). The answer for those is to build a place file. A **partially managed** project syncs only the folders the project file names. Everything else in the place stays as edited in Studio.

## What changed recently (Rojo changelog)
- **7.7.1 (2026-10-01):** Windows fixes. `rojo serve` had been silently stopping sync with verbatim `\\?\` paths, and sourcemap paths broke luau-lsp. Relevant here, because this PC is Windows.
- **7.7.0 (2026-07-01):** inf and nan properties sync, robust matching of same-named siblings, `serve` validates Host and Origin headers against DNS rebinding and warns when bound to a reachable address, and syncback improvements.
- **7.7.0-rc.1:** the `rojo syncback` command and the `syncbackRules` project field.

## Recipe: an isolated module library (safe pilot)
```json
{
  "name": "smash-shared-lib",
  "tree": {
    "$className": "DataModel",
    "ReplicatedStorage": { "SmashLib": { "$path": "src/SmashLib" } }
  }
}
```
```powershell
rojo build default.project.json -o smashlib_test.rbxl   # tested on the lab fixture 2026-10-25
rojo sourcemap default.project.json -o sourcemap.json    # tested on the lab fixture
rojo serve default.project.json                          # NOT run: would sync into whichever Studio connects
```
The pilot affects only a new `ReplicatedStorage.SmashLib` folder, holding pure helpers such as combo math or damage tables. Existing scripts never become Rojo-owned, so installers and live edits keep working.

## Applying it to SMASH
- **Good first targets:** brand-new pure modules with unit tests ([42](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md)).
- **Bad targets:**
  - UltimateClient101 and the Cues135 modules, which are edited live by VFX workflows;
  - anything with MeshParts or terrain.
- **`rojo serve` overwrites the synced folder in Studio whenever files change.** If another agent edits the same folder in Studio, the next file save wins silently. Never serve a folder that live sessions also edit.

## Failure checklist
- Serving a project whose tree includes services that live sessions edit.
- Expecting MeshId and terrain to sync.
- Connecting the plugin to the wrong Studio window (several can be open).
- Binding `serve` to a network-reachable address (7.7.0 warns about this).
- Treating `rojo upload` as harmless. It publishes ([34](34%20Place%20publishing%20API%20-%20test%20place%20only.md)).

## Sources
- [Rojo sync details](https://rojo.space/docs/v7/sync-details/) and [Porting an existing game](https://rojo.space/docs/v7/getting-started/existing-game/): fetched and read 2026-10-25.
- [Rojo CHANGELOG](https://github.com/rojo-rbx/rojo/blob/master/CHANGELOG.md): raw, read the 7.7.1, 7.7.0 and 7.7.0-rc.1 entries.
- [Roblox third-party tools page](https://create.roblox.com/docs/projects/external-tools).
- Local test: `rojo build` and `rojo sourcemap` on the scratch fixture `smash-lab`, 2026-10-25. Output was a 934-byte `.rbxl` and a sourcemap with correct class names.

## Evidence limits
`rojo serve` and the Studio plugin weren't exercised. Partial management on SMASH is a proposal.

## Next exercise
With owner approval, create `ReplicatedStorage.SmashLib` with one pure module through `rojo build` into a **copy**. Open it, and confirm it coexists with the rest of the place.

Related: [Track P index](INDEX.md) · [24 syncback](24%20Rojo%20syncback%20-%20pull%20a%20saved%20place%20into%20files%20for%20diffing.md) · [29 sourcemap](29%20luau-lsp%20and%20rojo%20sourcemap%20for%20type%20checking.md) · [22 Rokit](22%20Rokit%20toolchain%20pinning%20recipe.md)
