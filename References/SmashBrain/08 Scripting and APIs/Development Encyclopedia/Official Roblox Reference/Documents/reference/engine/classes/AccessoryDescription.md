---
title: AccessoryDescription — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AccessoryDescription.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AccessoryDescription.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AccessoryDescription

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AccessoryDescription.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the appearance of an [Accessory](Accessory.md) for the
[HumanoidDescription](HumanoidDescription.md).


**AccessoryDescription** is an object that stores the description for an
[Accessory](Accessory.md). It is meant to be placed underneath a
[HumanoidDescription](HumanoidDescription.md) in order to work with
[Humanoid:ApplyDescriptionAsync()](Humanoid.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### AccessoryDescription.AccessoryType

The [AccessoryType](../enums/AccessoryType.md) of the [Accessory](Accessory.md) referred to by this
description.


The [AccessoryType](../enums/AccessoryType.md) of the [Accessory](Accessory.md) referred to by this
description.


**Type:** AccessoryType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.AssetId

The asset ID that should be applied when applying this
[AccessoryDescription](AccessoryDescription.md).


The asset ID that should be applied when applying this
[AccessoryDescription](AccessoryDescription.md).


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.Instance

A reference to the [Instance](Instance.md) that should be applied when applying
this [AccessoryDescription](AccessoryDescription.md).


A reference to the [Instance](Instance.md) that should be applied when applying
this [AccessoryDescription](AccessoryDescription.md). This property can be used instead of
[AssetId](AccessoryDescription.md) to apply accessories without
uploading them to the platform.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.IsLayered

Whether the [Accessory](Accessory.md) is layered or rigid.


Whether the [Accessory](Accessory.md) is layered or rigid. This is intended to be
read-only. It will be corrected after calling
[Humanoid:ApplyDescriptionAsync()](Humanoid.md) if this property doesn't match
the actual [Accessory](Accessory.md) contents.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.Order

The layered clothing sort order, if the [Accessory](Accessory.md) is layered.


The [WrapLayer.Order](WrapLayer.md) value when applying the [Accessory](Accessory.md), if
it is layered.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.Position

The accessory adjustment position offset, if the [Accessory](Accessory.md) is
rigid.


The accessory adjustment position offset. Only applies if the
[Accessory](Accessory.md) is rigid.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.Puffiness

The layered clothing puffiness, if the [Accessory](Accessory.md) is layered.


The [WrapLayer.Puffiness](WrapLayer.md) value when applying the [Accessory](Accessory.md),
if it is layered.


**Type:** float

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.Rotation

The accessory adjustment rotation offset, if the [Accessory](Accessory.md) is
rigid.


The accessory adjustment rotation offset. Only applies if the
[Accessory](Accessory.md) is rigid.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### AccessoryDescription.Scale

The accessory adjustment scale, if the [Accessory](Accessory.md) is rigid.


The accessory adjustment scale. Only applies if the [Accessory](Accessory.md) is
rigid.


**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

## Methods

### AccessoryDescription:GetAppliedInstance

Returns the applied [Accessory](Accessory.md).


Returns the applied [Accessory](Accessory.md) if this [AccessoryDescription](AccessoryDescription.md)
is the child of an applied [HumanoidDescription](HumanoidDescription.md) parented to a
[Humanoid](Humanoid.md). Throws an error if this [AccessoryDescription](AccessoryDescription.md) is
not a child of a [HumanoidDescription](HumanoidDescription.md) that has been applied to a
[Humanoid](Humanoid.md), or if no matching applied instance is found.


**Returns**

- result (`Instance`): The applied [Accessory](Accessory.md).


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#accessorydescription) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
