---
title: MakeupDescription — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MakeupDescription.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MakeupDescription.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MakeupDescription

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MakeupDescription.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the appearance of a makeup item for the [HumanoidDescription](HumanoidDescription.md).


`MakeupDescription` is an object that stores the description for a makeup
item. It is meant to be placed underneath a [HumanoidDescription](HumanoidDescription.md) in
order to work with [Humanoid:ApplyDescriptionAsync()](Humanoid.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### MakeupDescription.AssetId

The asset ID that should be applied when applying this
[MakeupDescription](MakeupDescription.md).


The asset ID that should be applied when applying this
[MakeupDescription](MakeupDescription.md).


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### MakeupDescription.Instance

A reference to the [Instance](Instance.md) that should be used when applying this
[MakeupDescription](MakeupDescription.md).


A reference to the [Instance](Instance.md) that should be used when applying this
[MakeupDescription](MakeupDescription.md). This property can be used instead of
[AssetId](MakeupDescription.md) to apply makeup without
uploading it to the platform.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### MakeupDescription.MakeupType

The [MakeupType](../enums/MakeupType.md) of the makeup item referred to by this description.


The [MakeupType](../enums/MakeupType.md) of the makeup item referred to by this description.


**Type:** MakeupType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### MakeupDescription.Order

The layering sort order for the makeup item.


The sort order used when layering this makeup item relative to other
makeup items. Lower values are applied first, with higher values rendered
on top. If the same ordered values is used, the tie breaker will be the
AssetID.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

## Methods

### MakeupDescription:GetAppliedInstance

Returns the applied makeup [Instance](Instance.md).


Returns the applied makeup [Decal](Decal.md) if this [MakeupDescription](MakeupDescription.md)
is the child of an applied [HumanoidDescription](HumanoidDescription.md) parented to a
[Humanoid](Humanoid.md). However, if multiple [MakeupDescription](MakeupDescription.md) exist in
the parented [MakeupDescription](MakeupDescription.md), they will be composed into a
single makeup [Decal](Decal.md).


**Returns**

- result (`Instance`): The single composed makeup [Decal](Decal.md) parented under the
character's head.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#makeupdescription) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
