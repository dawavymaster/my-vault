---
title: PermissionLevelShown — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/PermissionLevelShown.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PermissionLevelShown.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# PermissionLevelShown

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/PermissionLevelShown.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Used to set the highest permission level that APIs have to have in order to be
shown in the Object Browser.


Used to set the highest permission level that APIs have to have in order to be
shown in the Object Browser.


## Items

### Game

Member must have no security permissions in order to be shown.


**Value:** 0

### RobloxGame

Member must have security permissions less than or equal to
**RobloxPlaceSecurity** to be shown.


**Value:** 1

### RobloxScript

Member must have security permissions less than or equal to
**RobloxScriptSecurity** to be shown.


**Value:** 2

### Studio

Member must have security permissions less than or equal to
**LocalUserSecurity** to be shown.


**Value:** 3

### Roblox

Member is shown no matter what security it has.


**Value:** 4

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
