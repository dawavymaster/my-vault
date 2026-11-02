---
title: CharacterControlMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/CharacterControlMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CharacterControlMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CharacterControlMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/CharacterControlMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies which character controller implementation an experience uses.


Controls the character controller selected by
[StarterPlayer.LuaCharacterController](../classes/StarterPlayer.md).


## Items

### Default

Uses Roblox's default character controller selection.


**Value:** 0

### Legacy

Uses the legacy character controller.


**Value:** 1

### NoCharacterController

Does not load a character controller.


**Value:** 2

### LuaCharacterController

Uses the Luau character controller.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
