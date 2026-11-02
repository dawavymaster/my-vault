---
title: BaseWrap — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/BaseWrap.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseWrap.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# BaseWrap

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseWrap.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract base class for [WrapTarget](WrapTarget.md) and [WrapLayer](WrapLayer.md) that stores
cage mesh data for layered clothing deformation.


The base class for [WrapTarget](WrapTarget.md) and [WrapLayer](WrapLayer.md) objects. Note that
[MeshPart](MeshPart.md) is the only valid parent type for [BaseWrap](BaseWrap.md) and that
it behaves more like a component of [MeshPart](MeshPart.md) than an independent
object.


**Inherits:** [Instance](Instance.md)

**Descendants:** [WrapDeformer](WrapDeformer.md), [WrapLayer](WrapLayer.md), [WrapTarget](WrapTarget.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### BaseWrap.CageMeshContent

The cage mesh this wrap uses to deform geometry, stored as a
[Content](../datatypes/Content.md) value.


The cage mesh this wrap uses to deform geometry, stored as a
[Content](../datatypes/Content.md) value that can reference an uploaded mesh asset or an
in-memory [EditableMesh](EditableMesh.md). Set automatically by the Importer. It is
the backing store for [BaseWrap.CageMeshId](BaseWrap.md): that property reads the
mesh ID from this content, and setting either keeps both in sync and
raises a change on both.

Defaults to an empty [Content](../datatypes/Content.md). Without a valid cage, the wrap
cannot contribute to layered clothing deformation for [WrapLayer](WrapLayer.md) or
[WrapTarget](WrapTarget.md).


**Type:** Content

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BaseWrap.CageMeshId

Asset ID for cage mesh.


This property is set up automatically by the 3D Importer.

Asset ID for cage mesh.


**Type:** ContentId

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BaseWrap.CageOrigin

Cage mesh offset relative to parent [MeshPart](MeshPart.md).


This property is set up automatically by the 3D Importer.

Cage mesh offset relative to parent [MeshPart](MeshPart.md).


**Type:** CFrame

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BaseWrap.CageOriginWorld

Cage mesh offset in world space.


Cage mesh offset in world space.


**Type:** CFrame

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

### BaseWrap.HSRAssetId

Asset ID for the hidden surface removal (HSR) data used by layered
clothing.


This property is not accessible through scripts but is viewable in the
Properties window for any [BaseWrap](BaseWrap.md) object. It references
precomputed data that determines which mesh triangles are hidden when
clothing layers overlap.


**Type:** ContentId

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BaseWrap.HSRContent

The hidden surface removal data for this wrap, stored as a
[Content](../datatypes/Content.md) value.


Hidden surface removal (HSR) data for this wrap, stored as a
[Content](../datatypes/Content.md) value that references a precomputed mesh asset. It is
the backing store for [BaseWrap.HSRAssetId](BaseWrap.md): that property reads the
asset ID from this content, and setting either keeps both in sync.

The content determines which mesh triangles are hidden when clothing
layers overlap so occluded geometry can be culled during layered clothing
deformation. Generated automatically when a [BaseWrap](BaseWrap.md) is published;
you do not need to set it manually.


**Type:** Content

**Security:** {"read": "RobloxScriptSecurity", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BaseWrap.ImportOrigin

Describes where a global zero was while authoring the cage mesh in an
asset creation tool.


This property is set up automatically by the 3D Importer.

Describes where a global zero was while authoring the cage mesh in an
asset creation tool such as Blender or Maya. This property is not used by
the deformer but it is useful for tools/aligning scripts, for example
aligning two parts by matching their pivots as follows:


**Code Samples:** ["BaseWrap-ImportOrigin"]

**Type:** CFrame

**Security:** {"read": "None", "write": "PluginSecurity"}

**Thread Safety:** ReadSafe

**Category:** Appearance

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### BaseWrap.ImportOriginWorld

Describes where the origin (in world space) was while authoring the cage
mesh in an asset creation tool.


Describes where the origin (in world space) was while authoring the cage
mesh in an asset creation tool such as Blender or Maya.


**Type:** CFrame

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#basewrap) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
