---
title: WrapTarget — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WrapTarget.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTarget.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WrapTarget

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapTarget.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The WrapTarget object defines a target. A target is the 3D body with only an
outer surface, or an Outer Cage.


The WrapTarget object defines a target. A target is the 3D body with only an
outer surface, or an Outer Cage.

This target, often an Avatar, is what 3D accessories (using WrapLayer) will be
applied to, allowing multiple accessories items to naturally layer over the
source target.


**Inherits:** [BaseWrap](BaseWrap.md)

**Memory Category:** Instances

## Properties

### WrapTarget.Color

Sets color used for the debug rendering. See [WrapTarget.DebugMode](WrapTarget.md).


Sets color used for the debug rendering. See [WrapTarget.DebugMode](WrapTarget.md)


**Type:** Color3

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Debug

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### WrapTarget.DebugMode

Allows switching between different debugging visualization modes for cage
meshes.


Allows switching between different debugging visualization modes for cage
meshes.


**Type:** WrapTargetDebugMode

**Tags:** ["NotReplicated", "NotScriptable"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Debug

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### WrapTarget.Stiffness

Defines how much the body mesh can be compressed by clothing.


Defines how much the body mesh can be compressed by clothing. Super tight
clothing may lead to an intersection between the clothing mesh and body
mesh. To solve this visual artifact, the deformer can compress the body
mesh slightly to solve possible intersections.

Valid range is 0 to 1. A value of 0 will compress the body mesh as much as
necessary to ensure that the intersections are eliminated (visible body
parts might look a little bit deformed). A value of 1 will prevent the
body mesh from being compressed (may lead to visible intersections or
Z-fighting). A value of 0.9 (default) is a reasonable default that solves
most of the intersections without introducing any significant body
deformation.


**Type:** float

**Tags:** ["Deprecated"]

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

## Methods

### WrapTarget:CreateTextureInCageSpaceAsync

Creates a new [EditableImage](EditableImage.md) in cage UV space from a texture in the
parent [MeshPart](MeshPart.md)'s UV space.


Creates a new [EditableImage](EditableImage.md) by transferring `texture` from the UV
space of this [WrapTarget](WrapTarget.md)'s parent [MeshPart](MeshPart.md) into the UV
space of the WrapTarget's cage. This method yields until the transfer is
complete and does not modify the input image.

For example, after a player paints makeup onto a head mesh in an
in-experience creation tool, use this method to transfer the texture into
cage UV space before uploading it for use with
[WrapTextureTransfer](WrapTextureTransfer.md). This method also supports cage-space texture
transfers unrelated to makeup. To transfer a texture in the opposite
direction, use [WrapTarget:CreateTextureInTargetSpaceAsync()](WrapTarget.md).

Use `options` to specify a region of cage UV space. Each supplied bound
must be a finite [Vector2](../datatypes/Vector2.md). If both bounds are supplied,
`MaxUVBounds` must be greater than `MinUVBounds` on both axes.
Unrecognized option keys raise an error.

This method requires the WrapTarget to be parented to a [MeshPart](MeshPart.md)
with valid mesh and cage data. It raises an error if the input or options
are invalid, required mesh data cannot be loaded, or the transfer fails.
If the device-specific editable memory budget is exhausted, it returns
`nil`. See [EditableImage](EditableImage.md) for additional usage requirements.


**Parameters**

- texture (`EditableImage`): The [EditableImage](EditableImage.md) in the UV space of this [WrapTarget](WrapTarget.md)'s
parent [MeshPart](MeshPart.md).


- options (`Dictionary?`): Optional dictionary containing controls for the transfer:

- `MinUVBounds` – A [Vector2](../datatypes/Vector2.md) specifying the minimum cage UV
  bound.
- `MaxUVBounds` – A [Vector2](../datatypes/Vector2.md) specifying the maximum cage UV
  bound.

Each omitted bound is calculated from the cage mesh. If neither is
specified, the bounds include the entire cage.


**Returns**

- result (`EditableImage`): A new [EditableImage](EditableImage.md) in cage UV space, or `nil` if the
device-specific editable memory budget is exhausted.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "DynamicGeneration"]

### WrapTarget:CreateTextureInTargetSpaceAsync

Creates a new [EditableImage](EditableImage.md) in the parent [MeshPart](MeshPart.md)'s UV
space from a texture in cage UV space.


Creates a new [EditableImage](EditableImage.md) by transferring `texture` from cage UV
space into the UV space of this [WrapTarget](WrapTarget.md)'s parent
[MeshPart](MeshPart.md). This method yields until the transfer is complete and
does not modify the input image.

The `wrapTextureTransfer` supplies the optional reference cage through
[WrapTextureTransfer.ReferenceCageMeshContent](WrapTextureTransfer.md) and the cage UV
bounds through [WrapTextureTransfer.UVMinBound](WrapTextureTransfer.md) and
[WrapTextureTransfer.UVMaxBound](WrapTextureTransfer.md). Use a WrapTextureTransfer under a
[Decal](Decal.md) on the same MeshPart as the WrapTarget.

For example, use this method to transfer a makeup texture you own into a
head mesh's UV space so players can edit it directly on the head in an
in-experience creation tool. This method also supports target-space
texture transfers unrelated to makeup. To transfer the edited texture back
into cage UV space, use
[WrapTarget:CreateTextureInCageSpaceAsync()](WrapTarget.md).

This method requires the WrapTarget to be parented to a [MeshPart](MeshPart.md)
with valid mesh and cage data. It raises an error if either input is
invalid, required mesh data cannot be loaded, or the transfer fails. If
the device-specific editable memory budget is exhausted, it returns `nil`.
See [EditableImage](EditableImage.md) for additional usage requirements.


**Parameters**

- texture (`EditableImage`): The [EditableImage](EditableImage.md) in cage UV space.


- wrapTextureTransfer (`WrapTextureTransfer`): The [WrapTextureTransfer](WrapTextureTransfer.md) associated with the same parent
[MeshPart](MeshPart.md) as this [WrapTarget](WrapTarget.md).


**Returns**

- result (`EditableImage`): A new [EditableImage](EditableImage.md) in the parent [MeshPart](MeshPart.md)'s UV space,
or `nil` if the device-specific editable memory budget is exhausted.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["AvatarAppearance", "DynamicGeneration"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#wraptarget) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
