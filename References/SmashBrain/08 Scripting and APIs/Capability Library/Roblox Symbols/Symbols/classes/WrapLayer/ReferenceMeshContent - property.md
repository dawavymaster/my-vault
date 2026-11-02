---
title: WrapLayer.ReferenceMeshContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WrapLayer/properties/WrapLayer.ReferenceMeshContent
owner: WrapLayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WrapLayer.yaml
source_sha256: e66fcfd6fbac17ffe2d0af4569f230cc2552e991ea1c2443b38785e60f9504e2
member_sha256: cd5bdf854aa4aabf23073fe5fc44407ebb36fd2c9fe3c24cb60f155ce184d924
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WrapLayer.ReferenceMeshContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapLayer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wraplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseWrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseWrap.md).

### Declaration

```text
WrapLayer.ReferenceMeshContent: Content
```

The reference mesh that defines the Inner Cage of the [WrapLayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapLayer.md),
stored as a [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) value.

The reference mesh that defines the inner cage of a [WrapLayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapLayer.md),
stored as a [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) value. Together with the outer cage from
[CageMeshContent](../BaseWrap/CageMeshContent%20-%20property.md), the inner cage describes
the surfaces used to fit and deform the accessory around an avatar and
underlying accessories without clipping. A [WrapLayer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapLayer.md) is only
considered valid once both its cage mesh and its reference mesh are set.

The reference mesh establishes the standard topology and UV coordinates
used for index matching. It is expected that for all catalog avatars this
points to one of the 15 standard reference meshes provided by Roblox, but
for some NPCs or a custom avatar system it might point to a different
mesh. This property is normally set up automatically by the Importer.

This [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)-typed property is the successor to
[WrapLayer.ReferenceMeshId](ReferenceMeshId%20-%20property.md) and reads and writes the same underlying
storage. Defaults to an empty [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md).

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "None",
    "write": "PluginSecurity"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WrapLayer#ReferenceMeshContent) · [Exact member record](../../../Records/Members/783d2457739394c5429c.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
