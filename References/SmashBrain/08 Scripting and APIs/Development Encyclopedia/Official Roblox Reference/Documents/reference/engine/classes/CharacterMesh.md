---
title: CharacterMesh — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CharacterMesh.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CharacterMesh.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CharacterMesh

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CharacterMesh.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Modifies the appearance of an R6 body part.


This property modifies the appearance of an R6 body part. It has no effect in
R15 characters.


**Inherits:** [CharacterAppearance](CharacterAppearance.md)

**Memory Category:** Instances

## Properties

### CharacterMesh.BaseTextureContent

The base texture applied to the mesh, as a [Content](../datatypes/Content.md) value.


The [Content](../datatypes/Content.md)-typed equivalent of
[CharacterMesh.BaseTextureId](CharacterMesh.md), holding the base texture applied to
the R6 body part's mesh. Supports
[asset URIs](../../../projects/assets/index.md#asset-uris). Can be
overridden by Shirts, Pants, T-Shirts, and
[CharacterMesh.OverlayTextureContent](CharacterMesh.md). Defaults to empty
[Content](../datatypes/Content.md).

Underlying storage for legacy [CharacterMesh.BaseTextureId](CharacterMesh.md): the two
stay in sync. Like the rest of [CharacterMesh](CharacterMesh.md), it only affects R6
characters.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### CharacterMesh.BaseTextureId

The texture of a CharacterMesh. It can be overridden by Shirts, Pants,
T-Shirts, and the [CharacterMesh.OverlayTextureId](CharacterMesh.md) property.


The texture of a CharacterMesh. It can be overridden by Shirts, Pants,
T-Shirts, and the [CharacterMesh.OverlayTextureId](CharacterMesh.md) property.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### CharacterMesh.BodyPart

The part of the Character's body that is affected.


The part of the Character's body that is affected.


**Type:** BodyPart

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### CharacterMesh.MeshContent

The mesh applied to the body part given by [CharacterMesh.BodyPart](CharacterMesh.md),
as a [Content](../datatypes/Content.md) value.


The [Content](../datatypes/Content.md)-typed equivalent of [CharacterMesh.MeshId](CharacterMesh.md).
Loads a mesh and applies it to the body part given by
[CharacterMesh.BodyPart](CharacterMesh.md). Supports
[asset URIs](../../../projects/assets/index.md#asset-uris). Defaults to
empty [Content](../datatypes/Content.md).

Underlying storage for legacy [CharacterMesh.MeshId](CharacterMesh.md): the two stay
in sync. Like the rest of [CharacterMesh](CharacterMesh.md), it only affects R6
characters.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### CharacterMesh.MeshId

Used to load a mesh file, and apply it to the given BodyPart.


Used to load a mesh file, and apply it to the given BodyPart.


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### CharacterMesh.OverlayTextureContent

The overlay texture that covers Shirts, Pants, T-Shirts, and the base
texture, as a [Content](../datatypes/Content.md) value.


The [Content](../datatypes/Content.md)-typed equivalent of
[CharacterMesh.OverlayTextureId](CharacterMesh.md). The overlay covers Shirts, Pants,
T-Shirts, and [CharacterMesh.BaseTextureContent](CharacterMesh.md). Supports
[asset URIs](../../../projects/assets/index.md#asset-uris). Defaults to
empty [Content](../datatypes/Content.md).

Setting either `OverlayTextureContent` or
[CharacterMesh.OverlayTextureId](CharacterMesh.md) updates the other; both reflect the
same texture. Like the rest of [CharacterMesh](CharacterMesh.md), it only affects R6
characters.


**Type:** Content

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

### CharacterMesh.OverlayTextureId

The assetId of the overlay texture. The overlay covers Shirts, Pants,
T-Shirts, and the [CharacterMesh.BaseTextureId](CharacterMesh.md).


The assetId of the overlay texture. The overlay covers Shirts, Pants,
T-Shirts, and the [CharacterMesh.BaseTextureId](CharacterMesh.md).


**Type:** int64

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["AvatarAppearance"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#charactermesh) — 4 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
