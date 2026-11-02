---
title: "Wally packages - when and how"
tags: [tools, wally, packages, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Wally packages: when and how

## Purpose
Know the exact steps for pulling in a community Luau package reproducibly, and the narrow cases where SMASH should do so at all. Track C rejected most frameworks (Knit is archived, ECS isn't worth a migration). This note covers mechanics, not endorsement.

## Mechanism
Wally is a package manager for Roblox:
1. `wally init` creates `wally.toml`, with `[package]` (name, version, registry, realm) and `[dependencies]` entries of the form `alias = "scope/name@version"`.
2. `wally install` downloads the packages into `Packages/` (shared realm) and `ServerPackages/` (server realm), and writes a `wally.lock`.
3. You then map `Packages` into the place through Rojo, for example under `ReplicatedStorage.Packages`.
4. Code requires them, for example `require(ReplicatedStorage.Packages.Trove)`.

The latest Wally release seen is v0.3.2. The Roblox docs example pins it through Rokit.

## Recipe (pilot in a separate tooling project)
```toml
# wally.toml
[package]
name = "hayks/smash-lib"
version = "0.1.0"
registry = "https://github.com/UpliftGames/wally-index"
realm = "shared"

[dependencies]
# example only; choose per track C verdicts (e.g. a cleanup helper if leaks are measured)
# Trove = "sleitnick/trove@<pinned>"
```
```json
{ "name": "smash-lib", "tree": { "$className": "DataModel",
  "ReplicatedStorage": { "Packages": { "$path": "Packages" }, "SmashLib": { "$path": "src" } } } }
```
```powershell
wally install
rojo build default.project.json -o smashlib_test.rbxl
```

## When SMASH should use it
- A measured problem a small, maintained package solves. Examples: a cleanup helper for leaking VFX instances, after [SceneAnalysis](14%20SceneAnalysisService%20performance%20probes.md) shows orphaned instances; or Jest-Lua for tests ([42](42%20jest-roblox-cli%20and%20Jest-Lua%20backends.md)).
- The package is pinned, its licence is recorded, and it is vendored into the place through a reviewed build. It is never fetched at runtime.

## When not to
- To replace working SMASH systems (persistence, networking) with a framework.
- When the place isn't Rojo-managed in that area. Hand-copying package files into Studio loses the lockfile's guarantees.

## Failure checklist
- An unpinned `^` version in the manifest without a lockfile.
- Forgetting the realm split, so server-only code ships to clients.
- Packages that require each other through relative paths Rojo doesn't map.
- Licence not recorded.
- Packages pulled in for one tiny function. Write the few lines instead.

## Sources
- [Wally README](https://github.com/UpliftGames/wally): raw read 2026-10-25.
- [Roblox third-party tools page](https://create.roblox.com/docs/projects/external-tools): the wally.toml example, `wally install`, and mapping Packages in default.project.json.
- [Track C index](../Tools%20Plugins%20Integrations/INDEX.md): library verdicts.

## Evidence limits
Wally isn't installed, so no recipe was run. Package ids in the comments are examples, not verified ids (track C notes some Wally ids as unverified).

## Next exercise
None until a measured need exists. When it does, run the pilot in a tooling folder and record the lockfile hash.

Related: [Track P index](INDEX.md) · [23 Rojo](23%20Rojo%20build%20and%20serve%20for%20a%20partially%20managed%20SMASH.md) · [C28 Knit archived](../Tools%20Plugins%20Integrations/28%20Knit%20is%20archived%20-%20keep%20plain%20ModuleScripts.md) · [C30 cleanup libs](../Tools%20Plugins%20Integrations/30%20Cleanup%20and%20signals%20-%20Trove%20Janitor%20GoodSignal.md)
