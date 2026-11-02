---
title: HumanoidDescription — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HumanoidDescription.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HumanoidDescription

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HumanoidDescription.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the appearance of a Humanoid character including body parts,
accessories, colors, scales, animations, and emotes.


**HumanoidDescription** is an object that stores a description of a
[Humanoid](Humanoid.md) for R6 and
[R15 rigs](../../../avatar/character-bodies/specifications.md#rigging). It can
be [applied](Humanoid.md) in order to set a rig's
scaling, clothing ([Shirt](Shirt.md), [Pants](Pants.md), [ShirtGraphic](https://create.roblox.com/docs/reference/engine/classes/ShirtGraphic.md%29),
[Accessories](Accessory.md), [Animations](Animation.md) and
[BodyColors](BodyColors.md).

You can get a HumanoidDescription by using the following functions:

- [Players:GetHumanoidDescriptionFromUserIdAsync()](Players.md), for an outfit
  currently being worn by a user on Roblox.
- [Players:GetHumanoidDescriptionFromOutfitIdAsync()](Players.md), for an outfit
  created by a user on Roblox.
- You can create a Humanoid rig model from a HumanoidDescription through
  [Players:CreateHumanoidModelFromDescriptionAsync()](Players.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### HumanoidDescription.AccessoryBlob

A JSON formatted array of Layered clothing where each table in the entry
in the array describes an accessory's AssetId, AccessoryType, Order, and
(optionally) Puffiness as key-value pairs.


A JSON formatted array of Layered clothing where each table in the entry
in the array describes an accessory's AssetId, AccessoryType, Order, and
(optionally) Puffiness as key-value pairs. This can be edited in the
properties windows for the [HumanoidDescription](HumanoidDescription.md).

To make changes from Luau (which is recommended over editing the JSON
directly), use [HumanoidDescription:SetAccessories()](HumanoidDescription.md) and
[HumanoidDescription:GetAccessories()](HumanoidDescription.md). These methods can also be
enabled to work with rigid accessories by setting IncludeRigidAccessories
parameters to true.


**Type:** string

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.BackAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to its back (such as capes).


**BackAccessory** is a comma-separated list of asset IDs that determine
what accessories should be added when the description is
[applied](Humanoid.md). The list cannot contain
duplicates.

An error is thrown if you try to apply a new description which shares any
assets with the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [FaceAccessory](HumanoidDescription.md),
  [FrontAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md),
  [HatAccessory](HumanoidDescription.md),
  [NeckAccessory](HumanoidDescription.md),
  [ShouldersAccessory](HumanoidDescription.md) and
  [WaistAccessory](HumanoidDescription.md), which are
  similar properties that apply accessories like this one


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.BodyTypeScale

Determines the factor by which the shape of a [Humanoid](Humanoid.md) is
interpolated from the standard R15 body shape (0) to a taller and more
slender body type (1).


**BodyTypeScale** determines the factor by which the shape of a
[Humanoid](Humanoid.md) is interpolated from the standard R15 body shape (0) to a
taller and more slender body type (1). Values outside the range of 0 to 1
are clamped. When the description is applied through
[Humanoid:ApplyDescriptionAsync()](Humanoid.md), this value maps to a
**BodyTypeScale** [NumberValue](NumberValue.md) within the [Humanoid](Humanoid.md).

Note that when the value of this property is 0, the
[ProportionScale](HumanoidDescription.md) property has
no effect.

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [ProportionScale](HumanoidDescription.md), which also
  affects rig proportions when this property is non-zero
- [WidthScale](HumanoidDescription.md),
  [HeightScale](HumanoidDescription.md) and
  [DepthScale](HumanoidDescription.md), which provide finer
  control over the dimensions of a rig
- [HeadScale](HumanoidDescription.md), which provides specific
  control over the scale of the rig's head


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scale

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.ClimbAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the [Animation.AnimationId](Animation.md)
to play when its [state](Humanoid.md) is
[Climbing](../enums/HumanoidStateType.md).


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), **ClimbAnimation** determines the
[Animation.AnimationId](Animation.md) to play when its
[state](Humanoid.md) is [Climbing](../enums/HumanoidStateType.md).

See also:

- [FallAnimation](HumanoidDescription.md),
  [IdleAnimation](HumanoidDescription.md),
  [JumpAnimation](HumanoidDescription.md),
  [RunAnimation](HumanoidDescription.md),
  [SwimAnimation](HumanoidDescription.md) and
  [WalkAnimation](HumanoidDescription.md), which are
  similar properties that determine animations to play on the rig


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.DepthScale

Determines by what factor the depth (back-to-front distance) of a
[Humanoid](Humanoid.md) is scaled.


**DepthScale** determines by what factor the depth (back-to-front
distance) of a [Humanoid](Humanoid.md) is scaled, as well as all accessories not
attached to its head. When the description is applied through
[Humanoid:ApplyDescriptionAsync()](Humanoid.md), this value maps to a
**BodyDepthScale** [NumberValue](NumberValue.md) within the Humanoid.

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BodyTypeScale](HumanoidDescription.md) and
  [ProportionScale](HumanoidDescription.md), which can
  provide more realistic rig proportions
- [WidthScale](HumanoidDescription.md) and
  [HeightScale](HumanoidDescription.md)


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scale

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.Face

Determines the asset ID of the Face to be applied to the [Humanoid](Humanoid.md).


**Face** determines the asset ID of the Face to be
[applied](Humanoid.md) to a [Humanoid](Humanoid.md).
The type of the asset ID provided **must be for a Face** type asset and
not a Decal or Image type asset.

The actual face texture is rendered using a [Decal](Decal.md) in the Head
named "face" or "Face".

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [GraphicTShirt](HumanoidDescription.md),
  [Shirt](HumanoidDescription.md) and
  [Pants](HumanoidDescription.md), which also apply textures to a
  rig
- [Head](HumanoidDescription.md), which can change the mesh of the
  head
- [FaceAccessory](HumanoidDescription.md), which can apply
  one or more [Accessory](Accessory.md) objects to the face


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Parts

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.FaceAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to the front of its face (such as glasses).


**FaceAccessory** is a comma-separated list of asset IDs that determine
what accessories should be added when the description is
[applied](Humanoid.md), usually those attached
to the front of its face (such as glasses). The list does not contain
duplicates.

An error is thrown if you try to apply a new description which shares any
assets with the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BackAccessory](HumanoidDescription.md),
  [FrontAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md),
  [HatAccessory](HumanoidDescription.md),
  [NeckAccessory](HumanoidDescription.md),
  [ShouldersAccessory](HumanoidDescription.md) and
  [WaistAccessory](HumanoidDescription.md), which are
  similar properties that apply accessories like this one
- [Face](HumanoidDescription.md), a property that determines what
  Face texture is used on the head


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.FallAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the [Animation.AnimationId](Animation.md)
to play when its [state](Humanoid.md) is
[Freefall](../enums/HumanoidStateType.md).


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), **FallAnimation** determines the
[Animation.AnimationId](Animation.md) to play when its
[state](Humanoid.md) is [Freefall](../enums/HumanoidStateType.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [ClimbAnimation](HumanoidDescription.md),
  [IdleAnimation](HumanoidDescription.md),
  [JumpAnimation](HumanoidDescription.md),
  [RunAnimation](HumanoidDescription.md),
  [SwimAnimation](HumanoidDescription.md) and
  [WalkAnimation](HumanoidDescription.md), which are
  similar properties that determine animations to play on the rig


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.FrontAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to front of its torso (such as medals or ties).


**FrontAccessory** is a comma-separated list of asset IDs that determine
what accessories should be added when the description is
[applied](Humanoid.md), usually those attached
to front of its torso (such as medals or ties). The list does not contain
duplicates.

An error is thrown if you try to apply a new description which shares any
assets with the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BackAccessory](HumanoidDescription.md),
  [FaceAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md),
  [HatAccessory](HumanoidDescription.md),
  [NeckAccessory](HumanoidDescription.md),
  [ShouldersAccessory](HumanoidDescription.md) and
  [WaistAccessory](HumanoidDescription.md), which are
  similar properties that apply accessories like this one


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.GraphicTShirt

Determines the [Graphic](ShirtGraphic.md) used by a
[ShirtGraphic](ShirtGraphic.md).


**GraphicTShirt** determines the [Graphic](ShirtGraphic.md) used
by a [ShirtGraphic](ShirtGraphic.md) instance when
[Humanoid:ApplyDescriptionAsync()](Humanoid.md) is called on a [Humanoid](Humanoid.md).
The asset type must be for a **T‑Shirt**, not a **Decal** or **Image**.

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Shirt](HumanoidDescription.md), which can provide the same
  functionality in addition to providing textures for the entire torso and
  arms
- [TorsoColor](HumanoidDescription.md), which can change the
  color of the torso underneath the t-shirt texture


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Clothes

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.HairAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to its head resembling hair.


**HairAccessory** is a comma-separated list of asset IDs that determine
what accessories should be added when the description is
[applied](Humanoid.md), usually those attached
to its head resembling hair. The list does not contain duplicates.

An error is thrown if you try to apply a new description which shares any
assets with the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BackAccessory](HumanoidDescription.md),
  [FaceAccessory](HumanoidDescription.md),
  [FrontAccessory](HumanoidDescription.md),
  [HatAccessory](HumanoidDescription.md),
  [NeckAccessory](HumanoidDescription.md),
  [ShouldersAccessory](HumanoidDescription.md) and
  [WaistAccessory](HumanoidDescription.md), which are
  similar properties that apply accessories like this one


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.HatAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to its head.


**HatAccessory** is a comma-separated list of asset IDs that determine
what accessories should be added when the description is
[applied](Humanoid.md), usually those attached
to its head. The list does not contain duplicates.

An error is thrown if you try to apply a new description which shares any
assets with the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BackAccessory](HumanoidDescription.md),
  [FaceAccessory](HumanoidDescription.md),
  [FrontAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md),
  [NeckAccessory](HumanoidDescription.md),
  [ShouldersAccessory](HumanoidDescription.md) and
  [WaistAccessory](HumanoidDescription.md), which are
  similar properties that apply accessories like this one


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.Head

Determines the asset ID of the Head to be applied to the [Humanoid](Humanoid.md).


**Head** determines the asset ID of the Head to be
[applied](Humanoid.md) to a [Humanoid](Humanoid.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Torso](HumanoidDescription.md),
  [RightArm](HumanoidDescription.md),
  [LeftArm](HumanoidDescription.md),
  [RightLeg](HumanoidDescription.md) and
  [LeftLeg](HumanoidDescription.md), which are similar
  properties that also control body part
- [HeadColor](HumanoidDescription.md), which controls the
  color of this limb
- [HatAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md) and
  [FaceAccessory](HumanoidDescription.md), which all can
  apply [Accessory](Accessory.md) objects which are joined to the head


**Type:** int64

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.HeadColor

Determines the [BodyColors.HeadColor3](BodyColors.md) and
[BodyColors.HeadColor](BodyColors.md) of a [Humanoid](Humanoid.md) when
[applied](Humanoid.md).


**HeadColor** determines the [BodyColors.HeadColor3](BodyColors.md) and
[BodyColors.HeadColor](BodyColors.md) of a [Humanoid](Humanoid.md) when the description is
[applied](Humanoid.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [TorsoColor](HumanoidDescription.md),
  [LeftArmColor](HumanoidDescription.md),
  [RightArmColor](HumanoidDescription.md),
  [LeftLegColor](HumanoidDescription.md), and
  [RightLegColor](HumanoidDescription.md), which are
  similar properties that also control body colors
- [Head](HumanoidDescription.md), which controls the mesh used for
  the head
- [Face](HumanoidDescription.md), which applies a texture to the
  front of the head


**Type:** Color3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Colors

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.HeadScale

Determines by what factor the **Head** object of a [Humanoid](Humanoid.md) is
scaled, as well as any accessories attached to it.


**HeadScale** determines by what factor the **Head** object of a
[Humanoid](Humanoid.md) is scaled, as well as any accessories attached to it
(such as those specified by
[HatAccessory](HumanoidDescription.md) and
[HairAccessory](https://create.roblox.com/docs/reference/engine/classes/HumanoidDescription.md%29). When the
description is applied through [Humanoid:ApplyDescriptionAsync()](Humanoid.md),
this value maps to a **HeadScale** [NumberValue](NumberValue.md) within the
[Humanoid](Humanoid.md).

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BodyTypeScale](HumanoidDescription.md) and
  [ProportionScale](HumanoidDescription.md), which can
  provide realistic rig proportions
- [WidthScale](HumanoidDescription.md),
  [HeightScale](HumanoidDescription.md) and
  [DepthScale](HumanoidDescription.md), which provide finer
  control over other dimensions of a rig


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scale

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.HeightScale

Determines by what factor the height (top-to-bottom distance) of a
[Humanoid](Humanoid.md) is scaled, as well as all accessories not attached to its
head.


**HeightScale** determines by what factor the height (top-to-bottom
distance) of a [Humanoid](Humanoid.md) is scaled, as well as all accessories not
attached to its head. When the description is applied through
[Humanoid:ApplyDescriptionAsync()](Humanoid.md), this value maps to a
**BodyHeightScale** [NumberValue](NumberValue.md) within the [Humanoid](Humanoid.md).

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BodyTypeScale](HumanoidDescription.md) and
  [ProportionScale](HumanoidDescription.md), which can
  provide more realistic rig proportions
- [WidthScale](HumanoidDescription.md) and
  [DepthScale](HumanoidDescription.md)


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scale

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.IdleAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the [Animation.AnimationId](Animation.md)
to play when its [state](Humanoid.md) is
[Running](../enums/HumanoidStateType.md) at a speed near zero.


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), **IdleAnimation** determines the
[Animation.AnimationId](Animation.md) to play when its
[state](Humanoid.md) is [Running](../enums/HumanoidStateType.md) at a
speed near zero.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [ClimbAnimation](HumanoidDescription.md),
  [FallAnimation](HumanoidDescription.md),
  [JumpAnimation](HumanoidDescription.md),
  [RunAnimation](HumanoidDescription.md),
  [SwimAnimation](HumanoidDescription.md) and
  [WalkAnimation](HumanoidDescription.md), which are
  similar properties that determine animations to play on the rig


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.JumpAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the [Animation.AnimationId](Animation.md)
to play when its [state](Humanoid.md) is
[Jumping](../enums/HumanoidStateType.md).


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), **JumpAnimation** determines the
[Animation.AnimationId](Animation.md) to play when its
[state](Humanoid.md) is [Jumping](../enums/HumanoidStateType.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [ClimbAnimation](HumanoidDescription.md),
  [FallAnimation](HumanoidDescription.md),
  [IdleAnimation](HumanoidDescription.md),
  [RunAnimation](HumanoidDescription.md),
  [SwimAnimation](HumanoidDescription.md) and
  [WalkAnimation](HumanoidDescription.md), which are
  similar properties that determine animations to play on the rig


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.LeftArm

Determines the asset ID of the LeftArm to be applied to the
[Humanoid](Humanoid.md).


**LeftArm** determines the asset ID of the LeftArm to be
[applied](Humanoid.md) to a [Humanoid](Humanoid.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Head](HumanoidDescription.md),
  [Torso](HumanoidDescription.md),
  [RightArm](HumanoidDescription.md),
  [RightLeg](HumanoidDescription.md) and
  [LeftLeg](HumanoidDescription.md), which are similar
  properties that also control body part
- [LeftArmColor](HumanoidDescription.md), which controls
  the color of this limb


**Type:** int64

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.LeftArmColor

Determines the [BodyColors.LeftArmColor3](BodyColors.md) and
[BodyColors.LeftArmColor](BodyColors.md) of a [Humanoid](Humanoid.md) when applied.


**LeftArmColor** determines the [BodyColors.LeftArmColor3](BodyColors.md) and
[BodyColors.LeftArmColor](BodyColors.md) of a [Humanoid](Humanoid.md) when the description
is [applied](Humanoid.md). For R15 and Rthro
rigs, this property controls both the upper, lower, and hand parts of the
left arm.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [HeadColor](HumanoidDescription.md),
  [TorsoColor](HumanoidDescription.md),
  [RightArmColor](HumanoidDescription.md),
  [LeftLegColor](HumanoidDescription.md), and
  [RightLegColor](HumanoidDescription.md), which are
  similar properties that also control body colors
- [LeftArm](HumanoidDescription.md), which controls the mesh
  used for this limb
- [Shirt](HumanoidDescription.md), which can apply a texture to
  this limb


**Type:** Color3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Colors

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.LeftLeg

Determines the asset ID of the LeftLeg to be applied to the
[Humanoid](Humanoid.md).


**LeftLeg** determines the asset ID of the LeftLeg to be
[applied](Humanoid.md) to a [Humanoid](Humanoid.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Head](HumanoidDescription.md),
  [Torso](HumanoidDescription.md),
  [RightArm](HumanoidDescription.md),
  [LeftArm](HumanoidDescription.md), and
  [RightLeg](HumanoidDescription.md), which are similar
  properties that also control body part
- [LeftLegColor](HumanoidDescription.md), which controls
  the color of this limb


**Type:** int64

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.LeftLegColor

Determines the [BodyColors.LeftLegColor3](BodyColors.md) and
[BodyColors.LeftLegColor](BodyColors.md) of a [Humanoid](Humanoid.md) when applied.


**LeftLegColor** determines the [BodyColors.LeftLegColor3](BodyColors.md) and
[BodyColors.LeftLegColor](BodyColors.md) of a [Humanoid](Humanoid.md) when the description
is [applied](Humanoid.md). For R15 and Rthro
rigs, this property controls both the upper, lower, and foot parts of the
left leg.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [HeadColor](HumanoidDescription.md),
  [TorsoColor](HumanoidDescription.md),
  [LeftArmColor](HumanoidDescription.md),
  [RightArmColor](HumanoidDescription.md), and
  [RightLegColor](HumanoidDescription.md), which are
  similar properties that also control body colors
- [LeftLeg](HumanoidDescription.md), which controls the mesh
  used for this limb
- [Pants](HumanoidDescription.md), which can apply a texture to
  this limb


**Type:** Color3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Colors

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.MoodAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the asset ID of the mood animation
that gives the character's face its persistent expression.


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this property sets the asset ID of the mood
animation to apply. The asset ID must be for a Mood animation asset.
Defaults to `0`, in which case the character's face uses its neutral rest
pose.

A mood animation applies a static facial pose to a character with a
Dynamic Head, giving the face a characteristic expression (such as a
smile) that persists while the head is otherwise idle.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [StaticFacialAnimation](HumanoidDescription.md),
  which disables animated facial movement so that a Dynamic Head displays
  a static mood pose instead


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.NeckAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to its neck (such as scarves or necklaces).


**NeckAccessory** is a comma-separated list of asset IDs that determine
what accessories should be added when the description is
[applied](Humanoid.md), usually those attached
to its neck (such as scarves or necklaces). The list does not contain
duplicates.

Any accessory can used in this property, even if it is meant to go in a
different accessory spot. For example, an accessory meant to go on your
back (such as a cape) could be included in
[HairAccessory](HumanoidDescription.md). An error is
thrown if you try to apply a new description which shares any assets with
the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BackAccessory](HumanoidDescription.md),
  [FaceAccessory](HumanoidDescription.md),
  [FrontAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md),
  [HatAccessory](HumanoidDescription.md),
  [ShouldersAccessory](HumanoidDescription.md) and
  [WaistAccessory](HumanoidDescription.md), which are
  similar properties that apply accessories like this one


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.Pants

Determines the [PantsTemplate](Pants.md) used by a
[Pants](Pants.md) instance.


**Pants** determines the [PantsTemplate](Pants.md) used by
a [Pants](Pants.md) instance when [Humanoid:ApplyDescriptionAsync()](Humanoid.md) is
called on a [Humanoid](Humanoid.md). The asset type must be for **Pants**, not a
**Decal** or **Image**.

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Shirt](HumanoidDescription.md), a similar property which
  applies to a [Shirt](Shirt.md) object
- [TorsoColor](HumanoidDescription.md),
  [LeftLegColor](HumanoidDescription.md) and
  [RightLegColor](HumanoidDescription.md), which can
  change the color of the body parts underneath the pants texture


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Clothes

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.ProportionScale

Determines how wide (0) or narrow (1) a [Humanoid](Humanoid.md) rig is.


**ProportionScale** determines how wide (0) or narrow (1) a
[Humanoid](Humanoid.md) rig is. Values outside the range of 0 to 1 are clamped.
When the description is applied through
[Humanoid:ApplyDescriptionAsync()](Humanoid.md), this value maps to a
**BodyProportionScale** [NumberValue](NumberValue.md) within the [Humanoid](Humanoid.md).

Note that when the value of
[BodyTypeScale](HumanoidDescription.md) is 0, this
property has no effect.

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BodyTypeScale](HumanoidDescription.md), which also
  affects rig proportions
- [WidthScale](HumanoidDescription.md),
  [HeightScale](HumanoidDescription.md) and
  [DepthScale](HumanoidDescription.md), which provide finer
  control over the dimensions of a rig
- [HeadScale](HumanoidDescription.md), which provides specific
  control over the scale of the rig's head


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scale

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.RightArm

Determines the asset ID of the RightArm to be applied to the
[Humanoid](Humanoid.md).


**RightArm** determines the asset ID of the RightArm to be
[applied](Humanoid.md) to a [Humanoid](Humanoid.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Head](HumanoidDescription.md),
  [Torso](HumanoidDescription.md),
  [LeftArm](HumanoidDescription.md),
  [RightLeg](HumanoidDescription.md) and
  [LeftLeg](HumanoidDescription.md), which are similar
  properties that also control body part
- [RightArmColor](HumanoidDescription.md), which controls
  the color of this limb


**Type:** int64

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.RightArmColor

Determines the [BodyColors.RightArmColor3](BodyColors.md) and
[BodyColors.RightArmColor](BodyColors.md) of a Humanoid when applied.


**RightArmColor** determines the [BodyColors.RightArmColor3](BodyColors.md) and
[BodyColors.RightArmColor](BodyColors.md) of a [Humanoid](Humanoid.md) when the
description is [applied](Humanoid.md). For R15
and Rthro rigs, this property controls both the upper, lower, and hand
parts of the right arm.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [HeadColor](HumanoidDescription.md),
  [TorsoColor](HumanoidDescription.md),
  [LeftArmColor](HumanoidDescription.md),
  [LeftLegColor](HumanoidDescription.md), and
  [RightLegColor](HumanoidDescription.md), which are
  similar properties that also control body colors
- [RightArm](HumanoidDescription.md), which controls the mesh
  used for this limb
- [Shirt](HumanoidDescription.md), which can apply a texture to
  this limb


**Type:** Color3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Colors

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.RightLeg

Determines the asset ID of the RightLeg to be applied to the
[Humanoid](Humanoid.md).


**RightLeg** determines the asset ID of the RightLeg to be
[applied](Humanoid.md) to a [Humanoid](Humanoid.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Head](HumanoidDescription.md),
  [Torso](HumanoidDescription.md),
  [RightArm](HumanoidDescription.md),
  [LeftArm](HumanoidDescription.md) and
  [LeftLeg](HumanoidDescription.md), which are similar
  properties that also control body part
- [RightLegColor](HumanoidDescription.md), which controls
  the color of this limb


**Type:** int64

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.RightLegColor

Determines the [BodyColors.RightLegColor3](BodyColors.md) and
[BodyColors.RightLegColor](BodyColors.md) of a Humanoid when applied.


**RightLegColor** determines the [BodyColors.RightLegColor3](BodyColors.md) and
[BodyColors.RightLegColor](BodyColors.md) of a [Humanoid](Humanoid.md) when the
description is [applied](Humanoid.md). For R15
and Rthro rigs, this property controls both the upper, lower, and foot
parts of the right leg.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [HeadColor](HumanoidDescription.md),
  [TorsoColor](HumanoidDescription.md),
  [LeftArmColor](HumanoidDescription.md),
  [RightArmColor](HumanoidDescription.md), and
  [LeftLegColor](HumanoidDescription.md), which are similar
  properties that also control body colors
- [RightLeg](HumanoidDescription.md), which controls the mesh
  used for this limb
- [Pants](HumanoidDescription.md), which can apply a texture to
  this limb


**Type:** Color3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Colors

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.RunAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the [Animation.AnimationId](Animation.md)
to play when its [state](Humanoid.md) is
[Running](../enums/HumanoidStateType.md) at a moderate speed.


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), **RunAnimation** determines the
[Animation.AnimationId](Animation.md) to play when its
[state](Humanoid.md) is [Running](../enums/HumanoidStateType.md) at a
moderate speed.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [ClimbAnimation](HumanoidDescription.md),
  [FallAnimation](HumanoidDescription.md),
  [IdleAnimation](HumanoidDescription.md),
  [JumpAnimation](HumanoidDescription.md),
  [SwimAnimation](HumanoidDescription.md) and
  [WalkAnimation](HumanoidDescription.md), which are
  similar properties that determine animations to play on the rig


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.Shirt

Determines the [ShirtTemplate](Shirt.md) used by a
[Shirt](Shirt.md) instance.


**Shirt** determines the [ShirtTemplate](Shirt.md) used by
a [Shirt](Shirt.md) instance when [Humanoid:ApplyDescriptionAsync()](Humanoid.md) is
called on a [Humanoid](Humanoid.md). The asset type must be for **Shirt**, not a
**Decal** or **Image**.

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Pants](HumanoidDescription.md), a similar property which
  applies to a [Pants](Pants.md) object
- [GraphicTShirt](HumanoidDescription.md), a similar
  property which applies to a [ShirtGraphic](ShirtGraphic.md) object
- [TorsoColor](HumanoidDescription.md),
  [LeftArmColor](HumanoidDescription.md) and
  [RightArmColor](HumanoidDescription.md), which can
  change the color of the body parts underneath the shirt texture


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Clothes

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.ShouldersAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to its shoulders (such as shoulder-mounted critters).


**ShouldersAccessory** is a comma-separated list of asset IDs that
determine what accessories should be added when the description is
[applied](Humanoid.md), usually those attached
to its shoulders (such as shoulder-mounted critters). The list does not
contain duplicates.

An error is thrown if you try to apply a new description which shares any
assets with the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BackAccessory](HumanoidDescription.md),
  [FaceAccessory](HumanoidDescription.md),
  [FrontAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md),
  [HatAccessory](HumanoidDescription.md),
  [NeckAccessory](HumanoidDescription.md) and
  [WaistAccessory](HumanoidDescription.md), which are
  similar properties that apply accessories like this one


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.StaticFacialAnimation

When `true`, disables facial animations on a Dynamic Head, displaying a
static mood pose instead. Defaults to `false`.


**StaticFacialAnimation** controls whether facial animations play when
this description is applied to a [Humanoid](Humanoid.md) with a Dynamic Head.
When set to `true`, the head displays a static mood pose without any
animated facial movement, achieving visual parity with classic face
decals.

Even with `StaticFacialAnimation` set to `true`,
[MoodAnimation](HumanoidDescription.md) still applies a
static pose to give the face its characteristic expression. Setting
`StaticFacialAnimation` to `true` is different from setting
`MoodAnimation` to `0`, which would result in the Dynamic Head's neutral
rest pose.

This is a per-description setting and does not affect other descriptions
or the user's avatar globally.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.SwimAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the [Animation.AnimationId](Animation.md)
to play when its [state](Humanoid.md) is
[Swimming](../enums/HumanoidStateType.md).


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), **SwimAnimation** determines the
[Animation.AnimationId](Animation.md) to play when its
[state](Humanoid.md) is [Swimming](../enums/HumanoidStateType.md)

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [ClimbAnimation](HumanoidDescription.md),
  [FallAnimation](HumanoidDescription.md),
  [IdleAnimation](HumanoidDescription.md),
  [JumpAnimation](HumanoidDescription.md),
  [RunAnimation](HumanoidDescription.md) and
  [WalkAnimation](HumanoidDescription.md), which are
  similar properties that determine animations to play on the rig


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.Torso

Determines the asset ID of the Torso to be applied to the
[Humanoid](Humanoid.md).


**Torso** determines the asset ID of the Torso to be
[applied](Humanoid.md) to a [Humanoid](Humanoid.md).

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [Head](HumanoidDescription.md),
  [RightArm](HumanoidDescription.md),
  [LeftArm](HumanoidDescription.md),
  [RightLeg](HumanoidDescription.md) and
  [LeftLeg](HumanoidDescription.md), which are similar
  properties that also control body part
- [TorsoColor](HumanoidDescription.md), which controls the
  color of this limb


**Type:** int64

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Parts

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.TorsoColor

Determines the [BodyColors.TorsoColor3](BodyColors.md) and
[BodyColors.TorsoColor](BodyColors.md) of a Humanoid when applied.


**TorsoColor** determines the [BodyColors.TorsoColor3](BodyColors.md) and
[BodyColors.TorsoColor](BodyColors.md) of a [Humanoid](Humanoid.md) when the description
is [applied](Humanoid.md). For R15 and Rthro
rigs, this property controls both the upper and lower parts of the torso.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [HeadColor](HumanoidDescription.md),
  [TorsoColor](HumanoidDescription.md),
  [LeftArmColor](HumanoidDescription.md),
  [RightArmColor](HumanoidDescription.md),
  [LeftLegColor](HumanoidDescription.md), and
  [RightLegColor](HumanoidDescription.md), which are
  similar properties that also control body colors
- [Torso](HumanoidDescription.md), which controls the mesh used
  for this body part
- [GraphicTShirt](HumanoidDescription.md) and
  [Shirt](HumanoidDescription.md), which can apply a texture to
  this body part


**Type:** Color3

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Body Colors

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.UseAvatarSettings

When `true`, applying this description also applies the experience's
Avatar Settings to the resulting model. Defaults to `false`.


When true, `Humanoid:ApplyDescriptionAsync` or
`Players:CreateHumanoidModelFromDescriptionAsync` will also apply the
Avatar Settings set for the universe to the model.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.WaistAccessory

A comma-separated list of asset IDs that will be added as
[Accessories](Accessory.md) to a [Humanoid](Humanoid.md) rig when
[applied](Humanoid.md), usually those attached
to its waist (such as belts).


**WaistAccessory** is a comma-separated list of asset IDs that determine
what accessories should be added when the description is
[applied](Humanoid.md), usually those attached
to its waist (such as belts). The list does not contain duplicates.

An error is thrown if you try to apply a new description which shares any
assets with the existing description but a different accessory property.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BackAccessory](HumanoidDescription.md),
  [FaceAccessory](HumanoidDescription.md),
  [FrontAccessory](HumanoidDescription.md),
  [HairAccessory](HumanoidDescription.md),
  [HatAccessory](HumanoidDescription.md),
  [NeckAccessory](HumanoidDescription.md) and
  [ShouldersAccessory](HumanoidDescription.md), which
  are similar properties that apply accessories like this one


**Type:** string

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Accessories

**Serialization:** {"can_load": true, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.WalkAnimation

When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), this determines the [Animation.AnimationId](Animation.md)
to play when its [state](Humanoid.md) is
[Running](../enums/HumanoidStateType.md) at a low speed.


When this description is [applied](Humanoid.md)
to a [Humanoid](Humanoid.md), **WalkAnimation** determines the
[Animation.AnimationId](Animation.md) to play when its
[state](Humanoid.md) is [Running](../enums/HumanoidStateType.md) at a
low speed

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [ClimbAnimation](HumanoidDescription.md),
  [FallAnimation](HumanoidDescription.md),
  [IdleAnimation](HumanoidDescription.md),
  [JumpAnimation](HumanoidDescription.md),
  [RunAnimation](HumanoidDescription.md) and
  [SwimAnimation](HumanoidDescription.md), which are
  similar properties that determine animations to play on the rig


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Animation

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.WidthScale

Determines by what factor the width (left-to-right distance) of a
[Humanoid](Humanoid.md) is scaled, as well as all accessories not attached to its
head.


**WidthScale** determines by what factor the width (left-to-right
distance) of a [Humanoid](Humanoid.md) is scaled, as well as all accessories not
attached to its head. When the description is applied through
[Humanoid:ApplyDescriptionAsync()](Humanoid.md), this value maps to a
**BodyWidthScale** [NumberValue](NumberValue.md) within the [Humanoid](Humanoid.md).

#### See Also

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [BodyTypeScale](HumanoidDescription.md) and
  [ProportionScale](HumanoidDescription.md), which can
  provide more realistic rig proportions
- [HeightScale](HumanoidDescription.md) and
  [DepthScale](HumanoidDescription.md)


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Scale

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

## Methods

### HumanoidDescription:AddEmote

Adds the emote to the description given a name and its asset ID.


**AddEmote** will add an Emote asset to the description given a name and
its asset ID. The asset ID must be for an "Emote" asset (see
[Featured emotes](https://www.roblox.com/catalog?Category=0&Subcategory=39)
in the Catalog).

You can add multiple emotes of the same name. All emotes of the same name
can be removed using
[RemoveEmote](HumanoidDescription.md). If an emote with
the same ID is added under the same name,
[EmotesChanged](HumanoidDescription.md) fires.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [GetEmotes](HumanoidDescription.md), which can be used to
  retrieve the emotes that have been added by this function
- [SetEmotes](HumanoidDescription.md) and
  [RemoveEmote](HumanoidDescription.md), which also
  manipulate what emotes have been added
- [EmotesChanged](HumanoidDescription.md), which fires
  after this function is called


**Parameters**

- name (`string`): A string that identifies what emote is being added. Example:
`"Salute"`.


- assetId (`int64`): An emote asset ID.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription:GetAccessories

Returns a table of an avatar's current accessories.


Returns a table of an avatar's current accessories. If the second
parameter (includeRigidAccessories) is true then the returned table will
also include entries for rigid accessories from the rigid accessory
properties.


**Code Samples:** ["get-accessories"]

**Parameters**

- includeRigidAccessories (`boolean`): Set to true if rigid accessories from the rigid accessory properties
should also be included in the return array. False means only include
layered clothing accessories from the AccessoryBlob.


**Returns**

- result (`List<AccessoriesInfo>`): Returns an array where each entry specifies for an individual
accessory the AccessoryType, AssetId, IsLayered, Order and Puffiness.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription:GetEmotes

Returns a dictionary of emotes that have been
[added](HumanoidDescription.md) or
[set](HumanoidDescription.md) to this description.


**GetEmotes** returns a dictionary of emotes that have been
[added](HumanoidDescription.md) or
[set](HumanoidDescription.md) to this description. The keys
of this dictionary are the names of the emotes, and the values are a
non-empty array of emote IDs for that name.

#### Example

```lua
local hd = Instance.new("HumanoidDescription")
hd:AddEmote("Salute", 3360689775)
local emotes = hd:GetEmotes()
for name, ids in emotes do
    print(("The emote %s has %d ids:"):format(name, #ids))
    for _, id in ids do
        print(id)
    end
end
```

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [SetEmotes](HumanoidDescription.md) and
  [AddEmote](HumanoidDescription.md), which can add emotes
  that may be returned by this function
- [EmotesChanged](HumanoidDescription.md), which fires
  with the value returned this function after it may have changed


**Returns**

- result (`Dictionary`): A dictionary of emotes where the key is the emote name and the value
is an array of emote asset IDs. Example:

```lua
{
    Salute = {3360689775},
    Agree = {4849487550},
    Disagree = {4849495710}
}
```

.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription:GetEquippedEmotes

Returns an array of tables describing the equipped emotes that have been
[set](HumanoidDescription.md).


**GetEquippedEmotes** returns an array of tables which indicate the `Name`
and `Slot` of each equipped emote as it was set by
[SetEquippedEmotes](HumanoidDescription.md).

#### Example

```lua
local hd = Instance.new("HumanoidDescription")
hd:SetEmotes({Salute = {3360689775}, Agree = {4849487550}})
hd:SetEquippedEmotes({"Salute", "Agree"})
-- Iterate over the equipped emotes:
for _, t in hd:GetEquippedEmotes() do
    print(("In slot %d: emote %s is equipped"):format(t.Slot, t.Name))
end
```

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [SetEquippedEmotes](HumanoidDescription.md), which
  sets the currently equipped emotes and changes what this function
  returns
- [EquippedEmotesChanged](HumanoidDescription.md),
  which fires when the function returned by this value may have changed


**Returns**

- result (`Array`): An array of tables describing the name and slot which each emote is
equipped. Example:

```lua
{
    {Slot = 3, Name = "Salute"},
    {Slot = 2, Name = "Agree"},
    {Slot = 1, Name = "Disagree"},
}
```

.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription:RemoveEmote

Removes any emotes that have been added under the given name.


**RemoveEmote** removes all emotes from the description that have been
[added](HumanoidDescription.md) or
[set](HumanoidDescription.md) under the given name. If there
are no added emotes with the given name, no error is thrown and
[EmotesChanged](HumanoidDescription.md) **does not** fire.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [SetEmotes](HumanoidDescription.md) and
  [AddEmote](HumanoidDescription.md), which can add emotes
  that may be removed
- [GetEmotes](HumanoidDescription.md), which can retrieve a
  dictionary of emotes that may be removed


**Parameters**

- name (`string`): The name of the emote as it was
[set](HumanoidDescription.md) or
[added](HumanoidDescription.md).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription:SetAccessories

Accepts a table that sets the accessories and related properties for an
avatar.


Accepts a table that sets the accessories and related properties for an
avatar. If the second parameter (includeRigidAccessories) is true, then
this function can also be used to set the rigid accessories in the rigid
accessory properties. In this case any table entry that does not have an
Order will be considered a rigid accessory and put in the appropriate
property according to the AccessoryType.


**Code Samples:** ["set-accessories"]

**Parameters**

- accessories (`Array`): Each entry specifies for an individual accessory the AccessoryType,
AssetId, IsLayered, Order and Puffiness.


- includeRigidAccessories (`boolean`): Set to true if rigid accessories are also included in the passed in
array (they would have to not specify Order).


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription:SetEmotes

Sets all of the emotes on this description.


**SetEmotes** sets all of the emotes on this description given a table
similar to that returned by
[GetEmotes](HumanoidDescription.md). It fires
[EmotesChanged](HumanoidDescription.md)

#### Example

```lua
local emotes = {
    Salute = {3360689775}, -- Syntax note: can also use ["Salute"] = ...
    Agree = {4849487550},
    Disagree = {4849495710}
}
local hd = Instance.new("HumanoidDescription")
hd:SetEmotes(emotes)
```

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [AddEmote](HumanoidDescription.md) and
  [RemoveEmote](HumanoidDescription.md) which can modify
  the added emotes on an individual level
- [EmotesChanged](HumanoidDescription.md), which fires
  when this function is called


**Parameters**

- emotes (`Dictionary`): A dictionary of emotes where the key is the emote name and the value
is an array of emote asset IDs. Example:

```lua
{
    Salute = {3360689775},
    Agree = {4849487550},
    Disagree = {4849495710}
}
```

.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription:SetEquippedEmotes

Sets the currently equipped emotes given an array of emote names.


**SetEquippedEmotes** sets the currently equipped emotes given an array of
emote names as they were passed to
[AddEmote](HumanoidDescription.md) or
[SetEmotes](HumanoidDescription.md). It can also take an
array of tables similar to that returned by
[GetEquippedEmotes](HumanoidDescription.md). Calling
this function fires
[EquippedEmotesChanged](HumanoidDescription.md).

#### Example

```lua
local hd = Instance.new("HumanoidDescription")
hd:SetEmotes({Salute = {3360689775}, Agree = {4849487550}})
-- Can provide either an array of strings... (index is slot number)
hd:SetEquippedEmotes({"Salute", "Agree"})
-- ...or an array of tables as returned by GetEquippedEmotes (Slot and Name keys set)
hd:SetEquippedEmotes({{Slot = 1, Name = "Salute"}, {Slot = 2, Name = "Agree"}})
```

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [GetEquippedEmotes](HumanoidDescription.md), which
  returns a value describing the equipped emotes set by this function
- [EquippedEmotesChanged](HumanoidDescription.md),
  which fires when this function is called


**Parameters**

- equippedEmotes (`Array`): An array of emote names. Example:

```lua
{ "Disagree", "Agree", "Salute" }
```

&ndash; OR &ndash; An array of tables describing the name and slot
which each emote is equipped. Example:

```lua
{
    {Slot = 3, Name = "Salute"},
    {Slot = 2, Name = "Agree"},
    {Slot = 1, Name = "Disagree"},
}
```

.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance"]

## Events

### HumanoidDescription.EmotesChanged

Fires when emotes are added, removed or set on this description.


**EmotesChanged** fires when emotes are
[added](HumanoidDescription.md),
[removed](HumanoidDescription.md) or
[set](HumanoidDescription.md) on the description. The event
fires with the new emote table as returned by
[GetEmotes](HumanoidDescription.md).

If [AddEmote](HumanoidDescription.md) is called with the same
name and ID as an existing emote, this event fires.

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [AddEmote](HumanoidDescription.md),
  [RemoveEmote](HumanoidDescription.md) and
  [HumanoidDescription:SetEmotes()](HumanoidDescription.md), which can cause this event to
  be fired


**Parameters**

- newEmotes (`Dictionary`): A dictionary of emotes where the key is the emote name and the value
is an array of emote asset IDs. Example:

```lua
{
    Salute = {3360689775},
    Agree = {4849487550},
    Disagree = {4849495710}
}
```

.


**Security:** None

**Capabilities:** ["AvatarAppearance"]

### HumanoidDescription.EquippedEmotesChanged

Fires when the equipped emotes are
[set](HumanoidDescription.md) on this description.


**EquippedEmotesChanged** fires when the equipped emotes are set on this
description using
[SetEquippedEmotes](HumanoidDescription.md). It
provides the new equipped emotes in a table like that returned by
[GetEquippedEmotes](HumanoidDescription.md).

#### Example

```lua
local hd = Instance.new("HumanoidDescription")
hd.EquippedEmotesChanged:Connect(function(equippedEmotes)
    print(("We have %d emotes equipped"):format(#equippedEmotes))
    for _, t in equippedEmotes do
        print(("In slot %d: emote %s is equipped"):format(t.Slot, t.Name))
    end
end)
hd:SetEquippedEmotes({"Salute", "Agree"}) --> We have 2 emotes equipped
```

See also:

- [HumanoidDescription System](../../../characters/appearance.md#humanoiddescription),
  for more information on [HumanoidDescription](HumanoidDescription.md).
- [SetEquippedEmotes](HumanoidDescription.md), which
  fires this event
- [GetEquippedEmotes](HumanoidDescription.md), which
  can be used to query the currently equipped emotes without this event
  firing


**Parameters**

- newEquippedEmotes (`Array`): An array of tables describing the name and slot which each emote is
equipped. Example:

```lua
{
    {Slot = 3, Name = "Salute"},
    {Slot = 2, Name = "Agree"},
    {Slot = 1, Name = "Disagree"},
}
```

.


**Security:** None

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#humanoiddescription) — 51 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
