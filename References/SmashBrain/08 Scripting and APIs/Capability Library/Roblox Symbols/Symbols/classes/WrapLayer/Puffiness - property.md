---
title: WrapLayer.Puffiness — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/WrapLayer/properties/WrapLayer.Puffiness
owner: WrapLayer
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/WrapLayer.yaml
source_sha256: e66fcfd6fbac17ffe2d0af4569f230cc2552e991ea1c2443b38785e60f9504e2
member_sha256: 072993030b1e49044db975f41158477070e893f85880cdc00b910e09c902dd40
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# WrapLayer.Puffiness — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WrapLayer.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wraplayer) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [BaseWrap](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BaseWrap.md).

### Declaration

```text
WrapLayer.Puffiness: float
```

Controls how much underlying clothing items inflate the current clothing
item.

Controls how much underlying clothing items inflate the current clothing
item.

Valid range is -1 to 1. A value of -1 compresses the clothing, body, and
all underlying layers such that the clothing itself takes the shape of the
body. A value of 0 makes the clothing item fit as if it was the only piece
of clothing being worn, compressing all underlying layers. A value of 1
(default) never compresses anything and infinitely inflates over
underlying clothing items.

**Type:** `float`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Deprecated"
  ],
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WrapLayer.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/WrapLayer#Puffiness) · [Exact member record](../../../Records/Members/1814bbea7f3787483f12.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
