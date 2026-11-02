---
title: UIAspectRatioConstraint.DominantAxis — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UIAspectRatioConstraint/properties/UIAspectRatioConstraint.DominantAxis
owner: UIAspectRatioConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UIAspectRatioConstraint.yaml
source_sha256: f9da05c95d1c36e3a83afa238c0d8926e0941e3e0745a7982e14706c0231521a
member_sha256: 81d05ff7488097fdee54db1a07a3b8dfd6c90b358d5c590c7d38d90213cf9021
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIAspectRatioConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UIAspectRatioConstraint.DominantAxis — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIAspectRatioConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uiaspectratioconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIConstraint.md).

### Declaration

```text
UIAspectRatioConstraint.DominantAxis: DominantAxis
```

Determines the axis to use when setting the new size of the object.

This property determines which axis to use when setting the new size of
the object, assuming it would otherwise exceed the size of the parent.

**Type:** `DominantAxis` — [DominantAxis](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/DominantAxis.md)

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
  "category": "Behavior",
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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UIAspectRatioConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UIAspectRatioConstraint#DominantAxis) · [Exact member record](../../../Records/Members/fd1d5058329771c7df8e.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
