---
title: AvatarSettingsCustomAccessoryMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsCustomAccessoryMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCustomAccessoryMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsCustomAccessoryMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsCustomAccessoryMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether `AvatarAccessoryRules` replaces player accessories with
experience-defined custom accessories.


Determines whether `AvatarAccessoryRules` replaces the player's rigid
accessories with experience-defined custom accessories. Used by
`CustomAccessoryMode`, which defaults to
[AvatarSettingsCustomAccessoryMode.PlayerChoice](AvatarSettingsCustomAccessoryMode.md). When set to
[AvatarSettingsCustomAccessoryMode.CustomAccessories](AvatarSettingsCustomAccessoryMode.md), the engine removes
existing player accessories in each enabled slot and replaces them with the
asset IDs specified by the per-slot `Custom*AccessoryEnabled` and
`Custom*AccessoryId` properties on `AvatarAccessoryRules`.


## Items

### PlayerChoice

No custom accessory replacement is applied; the player's own accessory
choices are displayed without modification.


**Value:** 0

**Tags:** ["Deprecated"]

### CustomAccessories

The experience replaces player accessories with custom accessories defined
by the per-slot properties on `AvatarAccessoryRules`.


**Value:** 1

**Tags:** ["Deprecated"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
