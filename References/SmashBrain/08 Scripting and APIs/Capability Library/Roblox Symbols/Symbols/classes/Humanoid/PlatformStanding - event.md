---
title: Humanoid.PlatformStanding — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Humanoid/events/Humanoid.PlatformStanding
owner: Humanoid
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Humanoid.yaml
source_sha256: 4ec90505ba6101df9852aeb8962a735952cb4eb5bb58e65010858bca1f0a9ac8
member_sha256: 4c16eefc49e3f563ad8adc02cc063279fb99e967452169257d8482b4814054c7
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Humanoid.PlatformStanding — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoid) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Humanoid.PlatformStanding(active: boolean)
```

Fires when the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) enters or leaves the `PlatformStanding`
[HumanoidStateType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidStateType.md).

This event fires when the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) enters or leaves the
`PlatformStanding` [HumanoidStateType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidStateType.md).

Whilst the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) is in the `PlatformStanding` state, the
[Humanoid.PlatformStand](PlatformStand%20-%20property.md) property will be _true_.

Whilst [Humanoid.PlatformStand](PlatformStand%20-%20property.md) is set to _true_, the
[Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) will be unable to move. For more information please see
the page for [Humanoid.PlatformStand](PlatformStand%20-%20property.md).

The PlatformStand [HumanoidStateType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidStateType.md) was associated with the now
disabled [Platform](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Platform.md) part. Despite this, it can still be used by
developers.

### Parameters

**active** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Whether the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) is entering or leaving the
`PlatformStanding` [HumanoidStateType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/HumanoidStateType.md).

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "capabilities": [
    "AvatarBehavior"
  ]
}
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#PlatformStanding) · [Exact member record](../../../Records/Members/b1b51706a827c71ae292.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
