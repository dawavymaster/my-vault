---
title: WrapLayer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WrapLayer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WrapLayer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The WrapLayer object defines a 3D accessory's inner and outer surfaces and
other properties related to layering accessories. These surfaces, or the Inner
Cage and Outer Cage, are similar to collision boxes, and describe the surfaces
of which other 3D accessories can be placed without clipping or breaking.


The WrapLayer object defines a 3D accessory's inner and outer surfaces and
other properties related to layering accessories. These surfaces, or the Inner
Cage and Outer Cage, are similar to collision boxes, and describe the surfaces
of which other 3D accessories can be placed without clipping or breaking.

Internally, WrapLayer also uses the UV layout of the Inner and Outer cages to
match coordinates to another 3D object's cage. This powers the deformation of
objects around differently shaped avatars and underlying accessories.


**Inherits:** [BaseWrap](BaseWrap.md)

**Memory Category:** Instances

## Properties

### WrapLayer.AutoSkin

Determines whether this WrapLayer automatically transfers skinning data
from the underlying body mesh to the clothing mesh.


Determines whether this WrapLayer automatically transfers skinning data
from the underlying body mesh to the clothing mesh. When set to
[EnabledOverride](../enums/WrapLayerAutoSkin.md), skinning is
applied regardless of whether the clothing mesh already has skinning data.
When set to [EnabledPreserve](../enums/WrapLayerAutoSkin.md),
skinning is only applied if the mesh does not already have skinning data.

This property requires [StarterPlayer.LoadCharacterLayeredClothing](StarterPlayer.md)
to be set to `Enabled` (or `Default`) in order to function. When layered
clothing is disabled, the auto-skinning pipeline does not run and this
property has no effect.

For more information, see
[Automatic Skinning Transfer](../../../avatar/automatic-skinning-transfer.md).


**Type:** WrapLayerAutoSkin

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.BindOffset

[CFrame](../datatypes/CFrame.md) is used to adjust a binding point for clothing item
mesh. Could be used to move and rotate clothing items. This property is
intended for fine-tuning only and it is heavily optional.


This property is intended for fine-tuning purposes and is highly optional.

[CFrame](../datatypes/CFrame.md) to adjust a binding point for a clothing item mesh.
Allows for fine-tuning of clothing items (slight adjustment of
position/rotation to get a unique look) in contexts such as community-made
avatar editors.


**Type:** CFrame

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Tuning

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.Color

Sets color used for the debug rendering. See [WrapTarget.DebugMode](WrapTarget.md).


Sets color used for the debug rendering. See [WrapTarget.DebugMode](WrapTarget.md)


**Type:** Color3

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Debug

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.DebugMode

Allows switching between different debugging visualization modes for cage
meshes.


Allows switching between different debugging visualization modes for cage
meshes.


**Type:** WrapLayerDebugMode

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Debug

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.Enabled

Allows for disabling of the [WrapLayer](WrapLayer.md) object as if it does not
exist.


Allows for disabling of the [WrapLayer](WrapLayer.md) object as if it does not
exist.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Behavior

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.Order

Controls the composition order for layered clothing.


Controls the composition order for layered clothing. Clothing items with
higher order will appear on top of clothing items with lower order. If two
items have the same order, the deformer composition order is ambiguous and
depends on serialization order. Default value is 1.


**Type:** int

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.Puffiness

Controls how much underlying clothing items inflate the current clothing
item.


Controls how much underlying clothing items inflate the current clothing
item.

Valid range is -1 to 1. A value of -1 compresses the clothing, body, and
all underlying layers such that the clothing itself takes the shape of the
body. A value of 0 makes the clothing item fit as if it was the only piece
of clothing being worn, compressing all underlying layers. A value of 1
(default) never compresses anything and infinitely inflates over
underlying clothing items.


**Type:** float

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.ReferenceMeshContent

The reference mesh that defines the Inner Cage of the [WrapLayer](WrapLayer.md),
stored as a [Content](../datatypes/Content.md) value.


The reference mesh that defines the inner cage of a [WrapLayer](WrapLayer.md),
stored as a [Content](../datatypes/Content.md) value. Together with the outer cage from
[CageMeshContent](BaseWrap.md), the inner cage describes
the surfaces used to fit and deform the accessory around an avatar and
underlying accessories without clipping. A [WrapLayer](WrapLayer.md) is only
considered valid once both its cage mesh and its reference mesh are set.

The reference mesh establishes the standard topology and UV coordinates
used for index matching. It is expected that for all catalog avatars this
points to one of the 15 standard reference meshes provided by Roblox, but
for some NPCs or a custom avatar system it might point to a different
mesh. This property is normally set up automatically by the Importer.

This [Content](../datatypes/Content.md)-typed property is the successor to
[WrapLayer.ReferenceMeshId](WrapLayer.md) and reads and writes the same underlying
storage. Defaults to an empty [Content](../datatypes/Content.md).


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.ReferenceMeshId

AssetID for reference mesh used to define Inner Cage of a 3D object.


AssetID for reference mesh used to define Inner Cage of a 3D object

Reference mesh is used to define standard topology and UV coordinates for
index matching. It is expected that for all catalog avatars, this will
point to one of 15 standard reference meshes provided by Roblox. But for
some NPCs or a custom avatar system, this might point to other meshes.

Note: this property is set up automatically by the FBX importer


**Type:** ContentId

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.ReferenceOrigin

Reference mesh offset relative to parent MeshPart (in the parent MeshPart
space)

Note: this property is set up automatically by the FBX importer.


Reference mesh offset relative to parent MeshPart (in the parent MeshPart
space)

Note: this property is set up automatically by the FBX importer


**Type:** CFrame

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.ReferenceOriginWorld

Reference mesh offset relative to parent MeshPart (in the world space)

Note: this property is set up automatically by the FBX importer.


Reference mesh offset relative to parent MeshPart (in the world space)

Note: this property is set up automatically by the FBX importer


**Type:** CFrame

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### WrapLayer.ShrinkFactor

Allows slight shrinking/expanding of the resulting render mesh, without
affecting any other layers.


This property is intended for fine-tuning purposes and is highly optional.

Allows slight shrinking/expanding of the resulting render mesh, without
affecting any other layers. This is useful in rare cases when the clothing
mesh does not precisely fit the underlying clothing layers (the cage is
usually slightly overestimated atop the real shape to avoid layer
interpenetration). Even slight overestimation has the tendency to
accumulate, especially when there are a lot of layers. While this is
usually not critical, some items like backpacks may be problematic.

Valid range is -1 to 1. A value of -1 will maximally expand while a value
of 1 will maximally shrink. A value of 0 (default) has no effect.


**Type:** float

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Tuning

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#wraplayer) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
