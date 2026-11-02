---
title: Humanoid.DisplayDistanceType — property
tags:
- roblox-symbol
- imported-reference
- property
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Humanoid/properties/Humanoid.DisplayDistanceType
owner: Humanoid
namespace: classes
kind: properties
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Humanoid.yaml
source_sha256: 4ec90505ba6101df9852aeb8962a735952cb4eb5bb58e65010858bca1f0a9ac8
member_sha256: 42603e05dec3f7c22989973197d05976584f80eaa85b572bd442e8a21617b9b4
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Humanoid.DisplayDistanceType — property

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoid) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Humanoid.DisplayDistanceType: HumanoidDisplayDistanceType
```

Controls the distance behavior of the humanoid's name and health display.

The **DisplayDistanceType** property controls the distance behavior of the
humanoid's name and health display. This property is set using the
[HumanoidDisplayDistanceType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidDisplayDistanceType.md) enum with three available values, each
with their own set of rules:

- When set to [Viewer](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidDisplayDistanceType.md), the humanoid sees
  the name/health of other humanoids within range of its own
  `NameDisplayDistance` and `HealthDisplayDistance`.
- When set to [Subject](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidDisplayDistanceType.md), the humanoid
  takes **full control** over its own name and health display through its
  `NameDisplayDistance` and `HealthDisplayDistance` values.
- When set to [None](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidDisplayDistanceType.md), the humanoid's name
  and health bar do not appear under any circumstances.

See
[Character Name/Health Display](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/characters/name-health-display.md)
for an in-depth guide on controlling the appearance of character names and
health bars.

**Type:** `HumanoidDisplayDistanceType` — [HumanoidDisplayDistanceType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidDisplayDistanceType.md)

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
    "AvatarAppearance"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "displaying-a-humanoid-s-health-and-name"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#DisplayDistanceType) · [Exact member record](../../../Records/Members/58abb8c887c80092d555.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
