---
title: UISizeConstraint.MinSize — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/UISizeConstraint/properties/UISizeConstraint.MinSize
owner: UISizeConstraint
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/UISizeConstraint.yaml
source_sha256: ebdf5034f3970f46b8a29285ec37216dc20300111de8b32adb868bb73a9a2a9a
member_sha256: 6199ad95cde9451cc1ec8539f9ea750a692214f139f95bbb9628094b3b2ce721
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UISizeConstraint.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# UISizeConstraint.MinSize — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UISizeConstraint.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#uisizeconstraint) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [UIConstraint](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/UIConstraint.md).

### Declaration

```text
UISizeConstraint.MinSize: Vector2
```

The smallest size, in pixels, the object is allowed to be.

The smallest size, in pixels, the object is allowed to be. The **X** and
**Y** of this value must be less than or equal to the corresponding
components of [MaxSize](MaxSize%20-%20property.md).

**Type:** `Vector2` — [Vector2](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/Vector2.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/UISizeConstraint.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/UISizeConstraint#MinSize) · [Exact member record](../../../Records/Members/3ec25a7d74d37f1605d0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
