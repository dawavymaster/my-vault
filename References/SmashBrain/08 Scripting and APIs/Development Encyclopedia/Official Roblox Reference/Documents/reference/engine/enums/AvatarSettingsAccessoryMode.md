---
title: AvatarSettingsAccessoryMode — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsAccessoryMode.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAccessoryMode.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsAccessoryMode

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAccessoryMode.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines whether `AvatarAccessoryRules` enforces custom size limits on rigid
accessories worn by player avatars.


Determines whether `AvatarAccessoryRules` enforces custom size limits on rigid
(non-layered) accessories worn by player avatars in the experience. Used by
`AccessoryMode`, which defaults to
[AvatarSettingsAccessoryMode.PlayerChoice](AvatarSettingsAccessoryMode.md). When set to
[AvatarSettingsAccessoryMode.CustomLimit](AvatarSettingsAccessoryMode.md), the engine evaluates each
rigid accessory against `LimitBounds` and applies the enforcement strategy in
`LimitMethod`.


## Items

### PlayerChoice

No custom size limits are applied to rigid accessories; the player's own
accessory choices are displayed without modification.


**Value:** 0

### CustomLimit

The experience enforces custom size limits on rigid accessories using the
LimitBounds and LimitMethod properties of `AvatarAccessoryRules`.


**Value:** 1

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
