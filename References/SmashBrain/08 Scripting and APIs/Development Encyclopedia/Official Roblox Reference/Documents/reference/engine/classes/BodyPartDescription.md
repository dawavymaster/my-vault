---
title: BodyPartDescription — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BodyPartDescription.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyPartDescription.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BodyPartDescription

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BodyPartDescription.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the appearance of an avatar body part for the
[HumanoidDescription](HumanoidDescription.md).


**BodyPartDescription** is an object that stores the description for an
avatar's body parts, such as the [Color](BodyPartDescription.md). It
is meant to be placed underneath a [HumanoidDescription](HumanoidDescription.md) in order to
work with [Humanoid:ApplyDescriptionAsync()](Humanoid.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### BodyPartDescription.AssetId

The asset ID that should be applied when applying this
[BodyPartDescription](BodyPartDescription.md).


The asset ID that should be applied when applying this
[BodyPartDescription](BodyPartDescription.md).


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyPartDescription.BodyPart

The type of body part.


The type of body part.


**Type:** BodyPart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyPartDescription.Color

The [Color3](../datatypes/Color3.md) for this body part.


The [Color3](../datatypes/Color3.md) for this body part.


**Type:** Color3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyPartDescription.HeadShape

Specifies the head shape identifier to apply to a Dynamic Head when this
[BodyPartDescription](BodyPartDescription.md) is applied.


**HeadShape** specifies a Classic Head shape identifier to apply to a
compatible Dynamic Head. This property is only relevant when
[BodyPart](BodyPartDescription.md) is set to
[Head](../enums/BodyPart.md) and [AssetId](BodyPartDescription.md)
references a Dynamic Head that supports head shapes.

#### Example

```lua
local AvatarEditorService = game:GetService("AvatarEditorService")

-- Get available head shapes for the user
local headShapes = AvatarEditorService:GetHeadShapesAsync(userId)

-- Create a BodyPartDescription for a Dynamic Head with a Classic shape
local bodyPartDescription = Instance.new("BodyPartDescription")
bodyPartDescription.BodyPart = Enum.BodyPart.Head
bodyPartDescription.AssetId = dynamicHeadAssetId
bodyPartDescription.HeadShape = headShapes[1] -- Apply the first owned head shape
bodyPartDescription.Parent = humanoidDescription

-- Apply the description
humanoid:ApplyDescriptionAsync(humanoidDescription)
```

See also:

- [AvatarEditorService:GetHeadShapesAsync()](AvatarEditorService.md), which returns head
  shape identifiers that can be used with this property
- [AssetId](BodyPartDescription.md), which specifies the Dynamic
  Head asset to apply the shape to
- [BodyPart](BodyPartDescription.md), which must be set to
  [Head](../enums/BodyPart.md) for this property to have effect
- [Humanoid:ApplyDescriptionAsync()](Humanoid.md), which applies the description
  containing this [BodyPartDescription](BodyPartDescription.md)


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BodyPartDescription.Instance

A reference to the [Instance](Instance.md) that should be applied when applying
this [BodyPartDescription](BodyPartDescription.md).


A reference to the [Instance](Instance.md) that should be applied when applying
this [BodyPartDescription](BodyPartDescription.md). This property can be used instead of
[AssetId](BodyPartDescription.md) to apply accessories without
uploading them to the platform. This can reference either a body part with
R15, **R15ArtistIntent** and **R6** folders, or only reference a single
subfolder.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#bodypartdescription) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
