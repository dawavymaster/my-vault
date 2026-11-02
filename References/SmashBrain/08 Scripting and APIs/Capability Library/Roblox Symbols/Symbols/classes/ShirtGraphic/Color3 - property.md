---
title: ShirtGraphic.Color3 — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ShirtGraphic/properties/ShirtGraphic.Color3
owner: ShirtGraphic
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ShirtGraphic.yaml
source_sha256: 9feeaaab7ea21bbdb71c40005b8c3a02f076eb016b2ead96589ef58d49d14587
member_sha256: bac1feb7bd6caf7a747bac6635d51861f5d63be8fccfaeefb8da6f3f96fc2a83
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ShirtGraphic.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ShirtGraphic.Color3 — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#shirtgraphic) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [CharacterAppearance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/CharacterAppearance.md).

### Declaration

```text
ShirtGraphic.Color3: Color3
```

Determines the colorization to be applied to the [ShirtGraphic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md)
texture.

This property determines the colorization to be applied to the
[ShirtGraphic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md) texture. It functions similarly to
[ImageLabel.ImageColor3](../ImageLabel/ImageColor3%20-%20property.md) except that it is applied to
[ShirtGraphic](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ShirtGraphic.md) textures. This is useful for creating shirt graphics
that have many different color variations but share the same basic look.

See also:

- [Clothing.Color3](../Clothing/Color3%20-%20property.md) which determines the colorization to be applied
  to the [Clothing](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Clothing.md) texture

**Type:** `Color3` — [Color3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Color3.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ShirtGraphic.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ShirtGraphic#Color3) · [Exact member record](../../../Records/Members/b8f074bb404992e9c5d4.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
