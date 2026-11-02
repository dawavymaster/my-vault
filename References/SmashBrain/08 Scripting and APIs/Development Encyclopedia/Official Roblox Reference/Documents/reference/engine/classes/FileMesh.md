---
title: FileMesh — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/FileMesh.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FileMesh.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# FileMesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FileMesh.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

The FileMesh object applies a mesh to a [BasePart](BasePart.md) when parented to it.
Its properties are inherited by the [SpecialMesh](SpecialMesh.md) object.


The FileMesh object applies a textured mesh to a [BasePart](BasePart.md) when
parented to it. Its properties are inherited by the [SpecialMesh](SpecialMesh.md)
object.

## What is a FileMesh?

FileMeshes allow user uploaded meshes to be applied to a [BasePart](BasePart.md). The
mesh that is applied is dependent on the [FileMesh.MeshId](FileMesh.md) property. A
texture can also be applied to this mesh using [FileMesh.TextureId](FileMesh.md).

Although it is not an abstract class, and can be used by developers, all
[FileMesh](FileMesh.md) properties are inherited by the [SpecialMesh](SpecialMesh.md) object. A
[SpecialMesh](SpecialMesh.md) behaves identically to the FileMesh object when its
[SpecialMesh.MeshType](SpecialMesh.md) is set to 'FileMesh'. Although both objects are
functional, the [SpecialMesh](SpecialMesh.md) object is the official supported class.

For more information on using meshes, please see the [SpecialMesh](SpecialMesh.md) page.


**Inherits:** [DataModelMesh](DataModelMesh.md)

**Descendants:** [SpecialMesh](SpecialMesh.md)

**Memory Category:** BaseParts

**Code Samples:** ["FileMesh-Offset-and-Scale"]

## Properties

### FileMesh.MeshContent

The mesh content applied to the parent [BasePart](BasePart.md), supporting asset
URIs and [EditableMesh](EditableMesh.md) objects.


The mesh content applied to the parent [BasePart](BasePart.md). This property
accepts [Content](../datatypes/Content.md) values including
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableMesh](EditableMesh.md) objects.

MeshContent is the underlying storage for [FileMesh.MeshId](FileMesh.md). Setting
[FileMesh.MeshId](FileMesh.md) writes through to this property, and reading
[FileMesh.MeshId](FileMesh.md) derives its value from this property. When
MeshContent is set to [Content.none](../datatypes/Content.md), no mesh is displayed.

This property is inherited by [SpecialMesh](SpecialMesh.md).


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### FileMesh.MeshId

The MeshId is the content ID of the mesh that is to be displayed.


The MeshId is the content ID of the mesh that is to be displayed.

The content ID for a mesh is generated when a developer uploads a mesh to
Roblox.


**Code Samples:** ["Mesh-VertexColor"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### FileMesh.TextureContent

The texture content applied to the mesh, supporting asset URIs and
[EditableImage](EditableImage.md) objects.


The texture content applied to the mesh. This property accepts
[Content](../datatypes/Content.md) values including
[asset URIs](../../../projects/assets/index.md#asset-uris) and
[EditableImage](EditableImage.md) objects.

TextureContent is the underlying storage for [FileMesh.TextureId](FileMesh.md).
Setting [FileMesh.TextureId](FileMesh.md) writes through to this property, and
reading [FileMesh.TextureId](FileMesh.md) derives its value from this property.
When TextureContent is set to [Content.none](../datatypes/Content.md), no texture is
applied to the mesh.

When TextureContent references an [EditableImage](EditableImage.md), the texture
live-updates with any edits to that object.

This property is inherited by [SpecialMesh](SpecialMesh.md).


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### FileMesh.TextureId

The TextureId is the content ID of the texture that is to be applied to
the mesh.


The TextureId is the content ID of the image that is to be applied to used
for the meshes texture. When the TextureId property is set to an empty
string, no texture will be applied to the mesh.

#### How can I change the texture of a mesh?

Using the TextureId property, the texture of a mesh can be changed without
having to reupload the mesh. To do this, a new image will need to be
uploaded to Roblox with the desired texture. The original texture image
file can be obtained by exporting the mesh using the 'Export Selection'
option in Roblox Studio. The image file will be saved alongside the
exported .obj file.

The new texture can then be re-uploaded to Roblox as a Decal and its
content ID can be applied to the mesh using the TextureId property.

#### How can I make a textured mesh?

A mesh can only be textured if the mesh has been UV mapped. UV mapping
refers to the practice of projecting a texture map onto a mesh. This
cannot be done using Roblox Studio and has to be done using an external 3D
modelling application such as [Blender][1].

[1]: https://www.blender.org/


**Code Samples:** ["Mesh-VertexColor"]

**Type:** ContentId

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20D-F.md#filemesh) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
