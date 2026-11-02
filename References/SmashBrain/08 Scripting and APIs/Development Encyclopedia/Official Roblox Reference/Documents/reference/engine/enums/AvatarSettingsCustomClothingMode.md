---
title: AvatarSettingsCustomClothingMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsCustomClothingMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCustomClothingMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsCustomClothingMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCustomClothingMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether an experience overrides a player's classic 2D or layered 3D
clothing with creator-specified assets or preserves the player's own clothing
choices.


Determines whether the classic 2D clothing or layered 3D clothing worn by
player avatars in an experience is controlled by the creator or left to each
player's own selection. Used by `AvatarClothingRules.CustomClothingMode`
within `AvatarSettings`.

When set to [AvatarSettingsCustomClothingMode.CustomClothing](AvatarSettingsCustomClothingMode.md), the engine
applies the asset IDs from the `AvatarClothingRules` custom clothing
properties to each player's [HumanoidDescription](../classes/HumanoidDescription.md) on join, replacing the
player's equipped clothing.


## Items

### PlayerChoice

Players keep their own clothing selections. The experience does not
override clothing assets. This is the default value.


**Value:** 0

**Tags:** ["Deprecated"]

### CustomClothing

The experience enforces creator-specified clothing assets from
`AvatarClothingRules`, overriding each player's own equipped clothing.


**Value:** 1

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
