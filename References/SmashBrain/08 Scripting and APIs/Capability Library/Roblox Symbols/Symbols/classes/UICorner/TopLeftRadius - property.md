---
title: UICorner.TopLeftRadius — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UICorner/properties/UICorner.TopLeftRadius
owner: UICorner
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UICorner.yaml
source_sha256: 6307cd6b2c06c2e54e4b5306338d52e26d8bea3c4b6f7520e8a30625a4bdaa23
member_sha256: 60dc370a000eaf0aa7c0f5f254da8cd07b995918ab4326ac41796598db323ff6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UICorner.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UICorner.TopLeftRadius — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UICorner.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uicorner) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIComponent](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIComponent.md).

### Declaration

```text
UICorner.TopLeftRadius: UDim
```

Determines the radius of the top-left corner.

This property is currently in beta. To use it, enable **New UI
Capabilities** in Studio's beta features window.

A [UDim](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim.md) property that determines the radius of the top-left
corner independently. Setting [CornerRadius](CornerRadius%20-%20property.md)
overwrites all four individual corner radii to the same value.

**Type:** `UDim` — [UDim](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim.md)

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
  "category": "Individual Corners",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": [
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UICorner.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UICorner#TopLeftRadius) · [Exact member record](../../../Records/Members/30b5a1c08fda10975a66.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
