---
title: ReflectionMetadataItem.UINumTicks — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ReflectionMetadataItem/properties/ReflectionMetadataItem.UINumTicks
owner: ReflectionMetadataItem
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ReflectionMetadataItem.yaml
source_sha256: 1a361046f1c7c41f4c94d2efe01222a761fabec48c901c84bd048fefedcf2ebc
member_sha256: ac247dde93ef4bad07b9cf36d6225570cb7da659592e337e6a7f4c8caa8cec27
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReflectionMetadataItem.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ReflectionMetadataItem.UINumTicks — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ReflectionMetadataItem.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#reflectionmetadataitem) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ReflectionMetadataItem.UINumTicks: double
```

The number of potential values the property's slider bar can be set to,
[ReflectionMetadataItem.UIMinimum](UIMinimum%20-%20property.md) and
[ReflectionMetadataItem.UIMaximum](UIMaximum%20-%20property.md).

The number of discrete tick positions on this property's Properties-window
slider, mapping each tick to a value between
[ReflectionMetadataItem.UIMinimum](UIMinimum%20-%20property.md) and
[ReflectionMetadataItem.UIMaximum](UIMaximum%20-%20property.md). Defaults to 0, in which case
Studio substitutes a built-in default number of intervals. It only takes
effect when the slider is active, which requires
[ReflectionMetadataItem.UIMinimum](UIMinimum%20-%20property.md) and
[ReflectionMetadataItem.UIMaximum](UIMaximum%20-%20property.md) to be set to different values.

**Type:** `double`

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
  "category": "Reflection",
  "serialization": {
    "can_load": true,
    "can_save": true
  },
  "capabilities": []
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReflectionMetadataItem.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataItem#UINumTicks) · [Exact member record](../../../Records/Members/869cd6917237f2425e7b.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
