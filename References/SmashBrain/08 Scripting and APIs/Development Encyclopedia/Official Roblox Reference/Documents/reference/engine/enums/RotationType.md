---
title: RotationType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/RotationType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RotationType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# RotationType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/RotationType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Controls how a player character's body rotation is determined — relative to
the camera direction or relative to the movement direction.


`RotationType` is used by [UserGameSettings.RotationType](../classes/UserGameSettings.md) to specify how
the local player's character orients its body. With
[RotationType.MovementRelative](RotationType.md) (the default), the character turns to
face whichever direction it is moving. With
[RotationType.CameraRelative](RotationType.md), the character's body continuously aligns
with the camera's look direction, enabling first-person-style aiming where the
character faces wherever the player is looking regardless of movement
direction.


## Items

### MovementRelative

The character's body rotation follows the direction of movement.


**Value:** 0

### CameraRelative

The character's body rotation continuously follows the camera's look
direction.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
