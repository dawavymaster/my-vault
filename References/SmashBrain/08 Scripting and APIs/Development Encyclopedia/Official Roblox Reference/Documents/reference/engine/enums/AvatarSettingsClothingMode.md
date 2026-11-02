---
title: AvatarSettingsClothingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsClothingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsClothingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsClothingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsClothingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether the experience applies a spatial bounding limit to layered
clothing on player characters.


Determines whether the experience applies a spatial bounding limit to layered
clothing on player characters. Used by `ClothingMode` to control how far
layered clothing accessories can extend from the character body. When set to
[AvatarSettingsClothingMode.CustomLimit](AvatarSettingsClothingMode.md), the engine reads `LimitBounds`
and clips layered clothing deformation to those bounds. Defaults to
[AvatarSettingsClothingMode.PlayerChoice](AvatarSettingsClothingMode.md).


## Items

### PlayerChoice

No spatial limit is applied to layered clothing; the player's layered
clothing accessories deform without a bounding constraint.


**Value:** 0

### CustomLimit

Applies a custom spatial limit to layered clothing based on `LimitBounds`.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
