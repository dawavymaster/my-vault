---
title: UICorner.CornerRadius — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UICorner/properties/UICorner.CornerRadius
owner: UICorner
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UICorner.yaml
source_sha256: 6307cd6b2c06c2e54e4b5306338d52e26d8bea3c4b6f7520e8a30625a4bdaa23
member_sha256: f9d5197a5803c0d450ddc975e1e1a891be8d7432ac712d09af83336919abbcb8
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UICorner.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UICorner.CornerRadius — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UICorner.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uicorner) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UICorner.CornerRadius: UDim
```

Sets all four corner radii at once and reads from
[TopLeftRadius](TopLeftRadius%20-%20property.md).

A convenience [UDim](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim.md) property that acts as a shorthand for the
four individual corner radius properties. Writing to this property sets
[TopLeftRadius](TopLeftRadius%20-%20property.md),
[TopRightRadius](TopRightRadius%20-%20property.md),
[BottomRightRadius](BottomRightRadius%20-%20property.md), and
[BottomLeftRadius](BottomLeftRadius%20-%20property.md) to the same value.
Reading this property returns the value of
[TopLeftRadius](TopLeftRadius%20-%20property.md).

**Type:** `UDim` — [UDim](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim.md)

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Appearance",
  "serialization": {
    "can_load": true,
    "can_save": false
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UICorner.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UICorner#CornerRadius) · [Exact member record](../../../Records/Members/3b632eac6c55930fd5c5.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
