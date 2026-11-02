---
title: ShirtGraphic.Graphic — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ShirtGraphic/properties/ShirtGraphic.Graphic
owner: ShirtGraphic
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ShirtGraphic.yaml
source_sha256: 9feeaaab7ea21bbdb71c40005b8c3a02f076eb016b2ead96589ef58d49d14587
member_sha256: 919a5d78d49ff2d7666b4d2ad07667ab0830880b8e9d25171f7307cfb6b21227
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ShirtGraphic.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ShirtGraphic.Graphic — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#shirtgraphic) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [CharacterAppearance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CharacterAppearance.md).

### Declaration

```text
ShirtGraphic.Graphic: ContentId
```

The content ID link pointing to the [ShirtGraphic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md) texture hosted on
the Roblox website. This property sets the texture associated with a
t-shirt.

The content ID link pointing to the [ShirtGraphic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md) texture hosted on
the Roblox website. This property sets the texture associated with a
t-shirt.

#### Finding the ID

This content ID is different than the website URL of the t-shirt. It can
be found by pasting the website URL of the t-shirt into the **Graphic**
property of the [ShirtGraphic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md) in Roblox Studio, as Studio will
correct it. Alternatively [InsertService:LoadAsset()](../InsertService/LoadAsset%20-%20method.md) can be used to
insert the t-shirt into the workspace, for example:

**Type:** `ContentId`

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "ShirtGraphic-Graphic"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ShirtGraphic.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ShirtGraphic#Graphic) · [Exact member record](../../../Records/Members/eff375eece4254310b80.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
