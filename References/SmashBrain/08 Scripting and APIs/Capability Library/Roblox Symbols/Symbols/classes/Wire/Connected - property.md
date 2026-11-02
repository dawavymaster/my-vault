---
title: Wire.Connected — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Wire/properties/Wire.Connected
owner: Wire
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Wire.yaml
source_sha256: 0925d97194d0f0c211e911ed32b98a15327dde12e891767ca080fac14191cbb5
member_sha256: 4cac2b75051d8db409d5c408b15a98b1b4dd717904306e796635713a7dc441c0
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Wire.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Wire.Connected — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) · [Owner symbol route](../../../Routes/Classes%20T-Z.md#wire) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Wire.Connected: boolean
```

Denotes whether the [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) is carrying a stream of data.

Denotes whether the [Wire](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Wire.md) is connected, meaning its
[SourceInstance](SourceInstance%20-%20property.md),
[TargetInstance](TargetInstance%20-%20property.md),
[SourceName](SourceName%20-%20property.md), and [TargetName](TargetName%20-%20property.md)
properties are all assigned, the corresponding
[SourceName](SourceName%20-%20property.md) and [TargetName](TargetName%20-%20property.md)
pins exist on [SourceInstance](SourceInstance%20-%20property.md) and
[TargetInstance](TargetInstance%20-%20property.md) respectively, and the
connection does not result in a cyclic processing graph.

**Type:** `boolean`

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "ReadOnly",
    "NotReplicated"
  ],
  "security": {
    "read": "None",
    "write": "None"
  },
  "thread_safety": "ReadSafe",
  "category": "Connections",
  "serialization": {
    "can_load": false,
    "can_save": true
  },
  "capabilities": [
    "Basic"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Wire.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Wire#Connected) · [Exact member record](../../../Records/Members/266d89fc4c837e949b38.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
