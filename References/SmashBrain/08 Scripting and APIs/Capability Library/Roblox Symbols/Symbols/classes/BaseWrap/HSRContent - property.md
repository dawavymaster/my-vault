---
title: BaseWrap.HSRContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/BaseWrap/properties/BaseWrap.HSRContent
owner: BaseWrap
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/BaseWrap.yaml
source_sha256: 0c248e8afdae717181ca8ec8d70ac0fdc50c14e5645958712b73e9ab9fa66675
member_sha256: 7d01cb505a899b2b0bbb5f248f8481e3b23ea070f437e45b4520274aa4a90419
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseWrap.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# BaseWrap.HSRContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseWrap.md) · [Owner symbol route](../../../Routes/Classes%20A-C.md#basewrap) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
BaseWrap.HSRContent: Content
```

The hidden surface removal data for this wrap, stored as a
[Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) value.

Hidden surface removal (HSR) data for this wrap, stored as a
[Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md) value that references a precomputed mesh asset. It is
the backing store for [BaseWrap.HSRAssetId](HSRAssetId%20-%20property.md): that property reads the
asset ID from this content, and setting either keeps both in sync.

The content determines which mesh triangles are hidden when clothing
layers overlap so occluded geometry can be culled during layered clothing
deformation. Generated automatically when a [BaseWrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseWrap.md) is published;
you do not need to set it manually.

**Type:** `Content` — [Content](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Content.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": {
    "read": "RobloxScriptSecurity",
    "write": "RobloxEngineSecurity"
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/BaseWrap.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/BaseWrap#HSRContent) · [Exact member record](../../../Records/Members/96b63fc07d15e870212f.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
