---
title: HandleAdornment.CFrame — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HandleAdornment/properties/HandleAdornment.CFrame
owner: HandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HandleAdornment.yaml
source_sha256: 01e670cfb8bccd916427517dffc1c35bf23a43e15b62157d5a3a2d78ac1dc6a7
member_sha256: 4a2651d6a2294c426f8dd42f14e4f2b47197386106568071253539d55a4cb0b6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HandleAdornment.CFrame — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#handleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [PVAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVAdornment.md).

### Declaration

```text
HandleAdornment.CFrame: CFrame
```

The position and rotation of the object relative to its
[PVAdornment.Adornee](../PVAdornment/Adornee%20-%20property.md).

[CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md) position and rotation relative to its
[PVAdornment.Adornee](../PVAdornment/Adornee%20-%20property.md), applied after any translations due to
[SizeRelativeOffset](SizeRelativeOffset%20-%20property.md).

**Type:** `CFrame` — [CFrame](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/CFrame.md)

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
    "Basic",
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HandleAdornment#CFrame) · [Exact member record](../../../Records/Members/0671f6d24dd308f5e02a.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
