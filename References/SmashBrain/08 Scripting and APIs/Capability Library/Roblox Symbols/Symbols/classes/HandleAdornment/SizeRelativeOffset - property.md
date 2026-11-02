---
title: HandleAdornment.SizeRelativeOffset — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HandleAdornment/properties/HandleAdornment.SizeRelativeOffset
owner: HandleAdornment
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HandleAdornment.yaml
source_sha256: 01e670cfb8bccd916427517dffc1c35bf23a43e15b62157d5a3a2d78ac1dc6a7
member_sha256: 34c5f1ceb151f6a7f14321e1c175bdb06526e172509209f58ec4a2a689c8b9d1
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HandleAdornment.SizeRelativeOffset — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#handleadornment) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [PVAdornment](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PVAdornment.md).

### Declaration

```text
HandleAdornment.SizeRelativeOffset: Vector3
```

The positional offset of the adornment based on the adornee's
[BasePart.Size](../BasePart/Size%20-%20property.md).

By default, an adornment draws in the center of its
[Adornee](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HandleAdornment.md), but this property shifts the
adornment's relative position based on the adornee's
[BasePart.Size](../BasePart/Size%20-%20property.md).

Note that the units of
[SizeRelativeOffset](SizeRelativeOffset%20-%20property.md) are a
**scale** based on the size of the adornee itself, such that a value of
`1` will move the adornment to the corresponding edge of the adornee. For
example, a value of [Vector3.new(0, 1, 0)](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md) will shift the
adornment to the exact top of its adornee.

**Type:** `Vector3` — [Vector3](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector3.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HandleAdornment.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HandleAdornment#SizeRelativeOffset) · [Exact member record](../../../Records/Members/9e3e455b7da2df4e1060.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
