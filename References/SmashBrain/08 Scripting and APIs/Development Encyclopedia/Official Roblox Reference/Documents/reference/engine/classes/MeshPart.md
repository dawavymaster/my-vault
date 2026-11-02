---
title: MeshPart — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MeshPart.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MeshPart

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MeshPart.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A form of [BasePart](BasePart.md) that includes a physically simulated custom mesh.


[MeshPart](MeshPart.md) is a form of [BasePart](BasePart.md) that includes a physically
simulated custom mesh. Unlike with other mesh classes, such as
[SpecialMesh](SpecialMesh.md) and [BlockMesh](BlockMesh.md), they are not parented to a
[BasePart](BasePart.md) but rather behave as a [BasePart](BasePart.md) in their own right.

The mesh and texture of a [MeshPart](MeshPart.md) are determined by the
[MeshId](MeshPart.md) and [TextureID](MeshPart.md)
properties. For more information, see [Meshes](../../../parts/meshes.md).


**Inherits:** [TriangleMeshPart](TriangleMeshPart.md)

**Memory Category:** BaseParts

## Properties

### MeshPart.DoubleSided

Determines whether to render both faces of polygons in the mesh.


This property determines whether to render both faces of polygons in the
mesh. This is useful for meshes that are typically modeled as "cards" such
as a leaf, hair, or cloth.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.HasJointOffset

Deprecated legacy flag associated with the part's
[JointOffset](MeshPart.md).


Deprecated legacy property associated with a [MeshPart](MeshPart.md)'s internal
[JointOffset](MeshPart.md). It is managed by the engine and
cannot be set by scripts. Do not use it in new work.


**Type:** boolean

**Tags:** ["Hidden", "Deprecated"]

**Deprecation Message:** This property is deprecated and should not be used in new work.


**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.HasSkinnedMesh

Indicates whether the mesh currently applied to the [MeshPart](MeshPart.md)
contains skinning (bone and joint) data.


Indicates whether the mesh currently applied to the [MeshPart](MeshPart.md)
contains skinning (bone and joint) data, such as a mesh authored with an
armature for skeletal deformation.

Defaults to `false`. The engine sets this automatically when a mesh is
loaded (`true` when the mesh data includes joints), so scripts cannot set
it.


**Type:** boolean

**Tags:** ["Hidden"]

**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.JointOffset

Deprecated. An offset once used to position a skinned mesh's joints.


Deprecated. A [Vector3](../datatypes/Vector3.md) offset once used to position a skinned
mesh's joints. Defaults to `0, 0, 0` and is reset whenever a new mesh is
applied to the part. Cannot be set by scripts; do not use it in new work.


**Type:** Vector3

**Tags:** ["Hidden", "Deprecated"]

**Deprecation Message:** This property is deprecated and should not be used in new work.


**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.MeshContent

The mesh that is displayed on the [MeshPart](MeshPart.md). Supports
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableMesh](EditableMesh.md) objects.


The mesh that is displayed on the [MeshPart](MeshPart.md). Supports
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableMesh](EditableMesh.md) objects.

Note that this property cannot be changed directly by scripts, as the
collision geometry of the mesh cannot be recomputed in real time. See
[AssetService:CreateMeshPartAsync()](AssetService.md) as a method to create a new
[MeshPart](MeshPart.md) from a given [Content](../datatypes/Content.md) with a specified
[CollisionFidelity](MeshPart.md).
[MeshPart:ApplyMesh()](MeshPart.md) can be used to overwrite the
[MeshContent](MeshPart.md),
[TextureContent](MeshPart.md), and collision geometry of
an existing [MeshPart](MeshPart.md).


**Type:** Content

**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.MeshId

The [asset URIs](../../../projects/assets/index.md#asset-uris) of the mesh
that is displayed on the [MeshPart](MeshPart.md). Reads and writes to
[MeshContent](MeshPart.md).


The [asset URIs](../../../projects/assets/index.md#asset-uris) of the mesh
that is displayed on the [MeshPart](MeshPart.md). Reads and writes to
[MeshContent](MeshPart.md).

Note that this property cannot be changed directly by scripts, as the
collision geometry of the mesh cannot be recomputed in real time. See
[AssetService:CreateMeshPartAsync()](AssetService.md) as a method to create a new
[MeshPart](MeshPart.md) from a given [Content](../datatypes/Content.md) with a specified
[CollisionFidelity](MeshPart.md).
[MeshPart:ApplyMesh()](MeshPart.md) can be used to overwrite the
[MeshContent](MeshPart.md),
[TextureContent](MeshPart.md), and collision geometry of
an existing [MeshPart](MeshPart.md).


**Type:** ContentId

**Security:** {"read": "None", "write": "NotAccessibleSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.RenderFidelity

The level of detail used to render the [MeshPart](MeshPart.md).


This property determines the level of detail that the [MeshPart](MeshPart.md)
will be shown in. It can be set to the possible values of the
[RenderFidelity](../enums/RenderFidelity.md) enum.

The default value is [Automatic](../enums/RenderFidelity.md), meaning
the mesh's detail is based on its distance from the camera as outlined in
the following table.

<table>
    <thead>
        <tr>
            <th>Distance From Camera</th>
            <th>Render Fidelity</th>
            <th>Example</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Less than 250 studs</td>
            <td>Highest</td>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Render-Fidelity-High.jpg)</td>
        </tr>
        <tr>
            <td>250-500 studs</td>
            <td>Medium</td>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Render-Fidelity-Medium.jpg)</td>
        </tr>
        <tr>
            <td>500 or more studs</td>
            <td>Lowest</td>
            <td>[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/modeling/meshes/Render-Fidelity-Low.jpg)</td>
        </tr>
    </tbody>
</table>


**Type:** RenderFidelity

**Tags:** ["NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.TextureContent

The texture applied to the [MeshPart](MeshPart.md). Supports
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableImage](EditableImage.md) objects.


The texture applied to the [MeshPart](MeshPart.md). Supports
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableImage](EditableImage.md) objects.

When this property is set to [Content.none](../datatypes/Content.md), no texture will be
applied to the mesh.

```
local Workspace = game:GetService("Workspace")

local meshPart = Workspace.MeshPart
meshPart.TextureContent = Content.none  -- No texture
```

Note that the [MeshContent](MeshPart.md) property cannot be
directly changed during runtime but the texture can.

##### Changing a Mesh Texture

Using the [TextureContent](MeshPart.md) property, the
texture of a mesh can be changed without having to re-upload the mesh. To
do this, a new image can be uploaded to Roblox with the desired texture.
The original texture image file can be obtained by exporting the mesh
using the **Export Selection** option in Studio. The image file will be
saved alongside the exported `.obj` file.

The new texture can then be uploaded to Roblox as a decal and its
[asset URI](../../../projects/assets/index.md#asset-uris) can be applied
to the mesh using the [TextureContent](MeshPart.md) or
[TextureID](MeshPart.md) property.

[TextureContent](MeshPart.md) can also be set to
reference an [EditableImage](EditableImage.md) that has not been published yet.

```
local AssetService = game:GetService("AssetService")
local Workspace = game:GetService("Workspace")

local meshPart = Workspace.MeshPart

local editableImage = AssetService:CreateEditableImageAsync(meshPart.TextureContent)
meshPart.TextureContent = Content.fromObject(editableImage)  -- Live updates
```

When [TextureContent](MeshPart.md) references an
[EditableImage](EditableImage.md), the texture will live update with any edits to the
[EditableImage](EditableImage.md) object.

##### Making a Textured Mesh

A mesh can only be textured if the mesh has been UV mapped, referring to
the practice of projecting a texture map onto a mesh. This cannot be done
using Roblox Studio and must be done using an external 3D modeling
application such as [Blender](https://www.blender.org/).


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### MeshPart.TextureID

The texture applied to the [MeshPart](MeshPart.md). Reads and writes to
[TextureContent](MeshPart.md).


The texture applied to the [MeshPart](MeshPart.md). Reads and writes to
[TextureContent](MeshPart.md).

When this property is set to an empty string, no texture will be applied
to the mesh.

```
local Workspace = game:GetService("Workspace")

local meshPart = Workspace.MeshPart
meshPart.TextureID = ""  -- No texture
```

Note that the [MeshPart.MeshId](MeshPart.md) property cannot be changed during
runtime but the texture can. See
[TextureContent](MeshPart.md) for details.


**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### MeshPart:ApplyMesh

Overwrites the [MeshContent](MeshPart.md),
[TextureContent](MeshPart.md), and collision geometry
properties of this [MeshPart](MeshPart.md) from the given source `meshPart`.


Overwrites the [MeshContent](MeshPart.md),
[TextureContent](MeshPart.md), and collision geometry
properties of this [MeshPart](MeshPart.md) from the given source `meshPart`.

Most of these properties are read-only and cannot be changed during
runtime on their own directly. To keep
[MeshContent](MeshPart.md) and physics data in sync, they
must be updated together.

Copies the following properties:

- [MeshPart.MeshContent](MeshPart.md) (implicitly updates
  [MeshId](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29)
- [MeshPart.TextureContent](MeshPart.md) (implicitly updates
  [TextureID](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29)
- [MeshPart.RenderFidelity](MeshPart.md)
- [MeshPart.CollisionFidelity](MeshPart.md) (with any internal collision
  geometry)
- [MeshPart.FluidFidelity](MeshPart.md) (with any internal aero geometry)
- [MeshPart.MeshSize](MeshPart.md)


**Parameters**

- meshPart (`Instance`): The source [MeshPart](MeshPart.md) whose
[MeshContent](MeshPart.md),
[TextureContent](MeshPart.md), and collision geometry
(along with [RenderFidelity](MeshPart.md),
[CollisionFidelity](MeshPart.md),
[FluidFidelity](MeshPart.md), and
[MeshSize](https://create.roblox.com/docs/reference/engine/classes/MeshPart.md%29) are copied onto this part. The
object must be a [MeshPart](MeshPart.md), otherwise the call throws an error.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#meshpart) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
