---
title: ScreenGui.DisplayOrder — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ScreenGui/properties/ScreenGui.DisplayOrder
owner: ScreenGui
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ScreenGui.yaml
source_sha256: 279147c10ee8dd6ecd533ff224844307b71e1999f79910d12fddde14535b985f
member_sha256: 29248ae06ebc066e6e344490eb3a26e72d1dfc9d0825a94c0a22735470253ab2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ScreenGui.DisplayOrder — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#screengui) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [LayerCollector](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/LayerCollector.md).

### Declaration

```text
ScreenGui.DisplayOrder: int
```

Controls the Z-index order in which multiple [ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) containers
are drawn.

This property controls the Z-index order in which multiple
[ScreenGui](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ScreenGui.md) containers are drawn. Those with a higher
[DisplayOrder](DisplayOrder%20-%20property.md) will be drawn on top of those
with a lower value.

**Type:** `int`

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ScreenGui.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ScreenGui#DisplayOrder) · [Exact member record](../../../Records/Members/3f4fea33c21512ff04f6.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
