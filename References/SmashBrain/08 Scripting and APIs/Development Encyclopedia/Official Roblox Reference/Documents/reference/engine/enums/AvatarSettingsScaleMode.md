---
title: AvatarSettingsScaleMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsScaleMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsScaleMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsScaleMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsScaleMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether the experience enforces a custom height range on player
characters or allows players to spawn at their natural avatar height.


Determines whether the experience overrides player character height with a
creator-defined range or leaves it at the player's own avatar height. Used by
`ScaleMode`. When set to [AvatarSettingsScaleMode.CustomScale](AvatarSettingsScaleMode.md), the
engine clamps character height to `CustomHeight` and applies layered clothing
bounds from the resulting body extents. Defaults to
[AvatarSettingsScaleMode.PlayerChoice](AvatarSettingsScaleMode.md).


## Items

### PlayerChoice

Characters spawn at their natural avatar height without any
experience-level height override. This is the default value.


**Value:** 0

### CustomScale

The experience clamps the character's height to the range specified by
`CustomHeight`, overriding the player's natural avatar height.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
