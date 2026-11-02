---
title: ReflectionMetadataItem.SliderScaling — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/ReflectionMetadataItem/properties/ReflectionMetadataItem.SliderScaling
owner: ReflectionMetadataItem
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/ReflectionMetadataItem.yaml
source_sha256: 1a361046f1c7c41f4c94d2efe01222a761fabec48c901c84bd048fefedcf2ebc
member_sha256: d152275673c943ce7ab00213444835568e5dfedc87d2338c12e70ed3b94e0c87
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReflectionMetadataItem.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# ReflectionMetadataItem.SliderScaling — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/ReflectionMetadataItem.md) · [Owner symbol route](../../../Routes/Classes%20Q-S.md#reflectionmetadataitem) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
ReflectionMetadataItem.SliderScaling: string
```

The scaling mode for this property's slider bar in the Properties window.

Determines how the Properties-window slider maps tick positions to values
between [ReflectionMetadataItem.UIMinimum](UIMinimum%20-%20property.md) and
[ReflectionMetadataItem.UIMaximum](UIMaximum%20-%20property.md). When set to "Square", the slider
uses a quadratic mapping so that ticks near the minimum give finer
control; any other value, including the default empty string, uses a
linear mapping. The slider only takes effect when its range is configured
through [ReflectionMetadataItem.UIMinimum](UIMinimum%20-%20property.md),
[ReflectionMetadataItem.UIMaximum](UIMaximum%20-%20property.md), and
[ReflectionMetadataItem.UINumTicks](UINumTicks%20-%20property.md), which all default to 0.

**Type:** `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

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

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ReflectionMetadataItem.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/ReflectionMetadataItem#SliderScaling) · [Exact member record](../../../Records/Members/8bd50d00abe877ff2091.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
