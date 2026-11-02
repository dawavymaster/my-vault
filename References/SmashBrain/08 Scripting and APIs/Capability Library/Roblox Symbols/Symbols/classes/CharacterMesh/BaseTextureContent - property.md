---
title: CharacterMesh.BaseTextureContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/CharacterMesh/properties/CharacterMesh.BaseTextureContent
owner: CharacterMesh
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/CharacterMesh.yaml
source_sha256: 42d14f62525ff19c994361cbf4138e32c683d1c735b5d92a49b7d6daeca630f2
member_sha256: b21317c44e42c9326a8e8906b09c8e7c4fa441ecc5bc22af068de8c5420f9fc7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CharacterMesh.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# CharacterMesh.BaseTextureContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CharacterMesh.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#charactermesh) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [CharacterAppearance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CharacterAppearance.md).

### Declaration

```text
CharacterMesh.BaseTextureContent: Content
```

The base texture applied to the mesh, as a [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) value.

The [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)-typed equivalent of
[CharacterMesh.BaseTextureId](BaseTextureId%20-%20property.md), holding the base texture applied to
the R6 body part's mesh. Supports
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md). Can be
overridden by Shirts, Pants, T-Shirts, and
[CharacterMesh.OverlayTextureContent](OverlayTextureContent%20-%20property.md). Defaults to empty
[Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md).

Underlying storage for legacy [CharacterMesh.BaseTextureId](BaseTextureId%20-%20property.md): the two
stay in sync. Like the rest of [CharacterMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CharacterMesh.md), it only affects R6
characters.

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Data",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "AvatarAppearance"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CharacterMesh.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/CharacterMesh#BaseTextureContent) · [Exact member record](../../../Records/Members/63e8dece347ba98633dd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
