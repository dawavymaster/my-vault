---
title: AvatarSettingsAccessoryLimitMethod — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/AvatarSettingsAccessoryLimitMethod.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAccessoryLimitMethod.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AvatarSettingsAccessoryLimitMethod

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/AvatarSettingsAccessoryLimitMethod.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Determines how `AvatarAccessoryRules` enforces accessory size limits when an
accessory exceeds the configured bounds.


Determines how `AvatarAccessoryRules` enforces accessory size limits when an
accessory exceeds `LimitBounds`. Used by `LimitMethod`, which defaults to
[AvatarSettingsAccessoryLimitMethod.Remove](AvatarSettingsAccessoryLimitMethod.md). Only takes effect when
`AccessoryMode` is [AvatarSettingsAccessoryMode.CustomLimit](AvatarSettingsAccessoryMode.md).


## Items

### Scale

Scales down rigid accessories that exceed the configured bounds, or
removes them if scaling would reduce them below minimum size thresholds.


**Value:** 0

### Remove

Destroys any rigid accessory whose bounding box exceeds the configured
bounds.


**Value:** 1

### PreviewScale

Reports whether an accessory would be scaled or removed for exceeding the
configured bounds without actually modifying it.


**Value:** 2

### PreviewRemove

Reports whether an accessory would be removed for exceeding the configured
bounds without actually destroying it.


**Value:** 3

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
