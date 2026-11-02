---
title: FileMesh.TextureContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/FileMesh/properties/FileMesh.TextureContent
owner: FileMesh
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/FileMesh.yaml
source_sha256: 2d13af74cdcae150851a2e543ba0ea1bcd7fa632d6bbd0d2ebbb8ce12c0a4cd9
member_sha256: ee4cb6575685be316c910d4e77d355042af33c4c2345506dbf4738b26d6b0bc2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FileMesh.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# FileMesh.TextureContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/FileMesh.md) · [Owner symbol route](../../../Routes/Classes%20D-F.md#filemesh) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [DataModelMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/DataModelMesh.md).

### Declaration

```text
FileMesh.TextureContent: Content
```

The texture content applied to the mesh, supporting asset URIs and
[EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) objects.

The texture content applied to the mesh. This property accepts
[Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) values including
[asset URIs](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md) and
[EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md) objects.

TextureContent is the underlying storage for [FileMesh.TextureId](TextureId%20-%20property.md).
Setting [FileMesh.TextureId](TextureId%20-%20property.md) writes through to this property, and
reading [FileMesh.TextureId](TextureId%20-%20property.md) derives its value from this property.
When TextureContent is set to [Content.none](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md), no texture is
applied to the mesh.

When TextureContent references an [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md), the texture
live-updates with any edits to that object.

This property is inherited by [SpecialMesh](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/SpecialMesh.md).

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
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/FileMesh.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/FileMesh#TextureContent) · [Exact member record](../../../Records/Members/3e730577cff4f09858fd.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
