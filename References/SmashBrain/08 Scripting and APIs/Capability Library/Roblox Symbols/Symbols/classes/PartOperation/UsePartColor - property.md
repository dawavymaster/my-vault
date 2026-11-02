---
title: PartOperation.UsePartColor — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/PartOperation/properties/PartOperation.UsePartColor
owner: PartOperation
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/PartOperation.yaml
source_sha256: 8a6932b2836cfde97d18c3e4d8229a33f04a7edef377532a72b3e7abeeee0165
member_sha256: 7e63f5e79b443561257017f6643e8f9760ce37d8909681684e86d636c3a586cf
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# PartOperation.UsePartColor — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) · [Owner symbol route](../../../Routes/Classes%20N-P.md#partoperation) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [TriangleMeshPart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/TriangleMeshPart.md).

### Declaration

```text
PartOperation.UsePartColor: boolean
```

Sets whether the [PartOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) can be recolored using inherited
color properties.

Sets whether the [PartOperation](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/PartOperation.md) can be recolored using the
[BasePart.Color](../BasePart/Color%20-%20property.md) or [BasePart.BrickColor](../BasePart/BrickColor%20-%20property.md) properties. When
true, the entire union will be colored as per [Color](../BasePart/Color%20-%20property.md)
or [BrickColor](../BasePart/BrickColor%20-%20property.md). When false, the parts in the
union will maintain their original colors from before the onion operation
was performed.

**Type:** `boolean`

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
    "CSG"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/PartOperation.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/PartOperation#UsePartColor) · [Exact member record](../../../Records/Members/f2494cb6f34fced6e212.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
