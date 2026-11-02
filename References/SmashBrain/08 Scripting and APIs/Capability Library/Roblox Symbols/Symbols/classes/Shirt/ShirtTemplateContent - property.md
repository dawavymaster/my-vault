---
title: Shirt.ShirtTemplateContent — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Shirt/properties/Shirt.ShirtTemplateContent
owner: Shirt
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Shirt.yaml
source_sha256: 889ecef92234303f588e288f82ab8617131fc719d3e53aa40a05a4273981da96
member_sha256: 2c9f54b8605caa94cd3caaf611ff0a0533aea87335cf0cb620c17c3d90c778c1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Shirt.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Shirt.ShirtTemplateContent — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Shirt.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#shirt) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Clothing](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Clothing.md).

### Declaration

```text
Shirt.ShirtTemplateContent: Content
```

Specifies the asset URI of the shirt texture.

Specifies the shirt texture using an
[asset URI](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/projects/assets/index.md). Although this
property uses Datatype.Content, it does not support [EditableImage](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/EditableImage.md)
objects.

Setting `ShirtTemplateContent` updates [Shirt.ShirtTemplate](ShirtTemplate%20-%20property.md);
likewise, setting `ShirtTemplate` updates this property. Both share the
same clothing texture data.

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Shirt.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Shirt#ShirtTemplateContent) · [Exact member record](../../../Records/Members/5f4790f580d39e4fd39a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
