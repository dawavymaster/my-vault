---
title: UIGridLayout.CellSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIGridLayout/properties/UIGridLayout.CellSize
owner: UIGridLayout
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIGridLayout.yaml
source_sha256: d9a9cd4816984fd82bac3c05f1daff9a5034e927b9b72f6a1abda52e2a36af0e
member_sha256: 17fc633786903bfbcc74bc959a80ec1572a9474063c7e6bb634ca7fbfb3d36e2
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridLayout.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIGridLayout.CellSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridLayout.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uigridlayout) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIGridStyleLayout](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIGridStyleLayout.md).

### Declaration

```text
UIGridLayout.CellSize: UDim2
```

Determines the size of each element in the grid.

(default {0, 100},{0, 100}) Determines the size of each element in the
grid. As with all UDim2s, this size can be both in a percentage of the
parent container's size and raw pixel offset. If the element being size
has a [UIConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIConstraint.md) then the size will be determined by the
constraint, not the grid.

**Type:** `UDim2` — [UDim2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/UDim2.md)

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
    "UI"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIGridLayout.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIGridLayout#CellSize) · [Exact member record](../../../Records/Members/42e1f7385998c2cce3cf.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
