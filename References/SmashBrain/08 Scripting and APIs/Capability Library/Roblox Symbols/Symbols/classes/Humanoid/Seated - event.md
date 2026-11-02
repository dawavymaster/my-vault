---
title: Humanoid.Seated — event
tags:
- roblox-symbol
- imported-reference
- event
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/Humanoid/events/Humanoid.Seated
owner: Humanoid
namespace: classes
kind: events
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/Humanoid.yaml
source_sha256: 4ec90505ba6101df9852aeb8962a735952cb4eb5bb58e65010858bca1f0a9ac8
member_sha256: 2faf2a3f90dec312a507252c859926a90dc411c1f26e11d49fc16da2b2b3fec6
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# Humanoid.Seated — event

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#humanoid) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
Humanoid.Seated(active: boolean, currentSeatPart: BasePart)
```

Fired when a [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) either sits in a [Seat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Seat.md) or
[VehicleSeat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VehicleSeat.md) or gets up.

This event fires when a [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) either sits in or gets up from a
[Seat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Seat.md) or [VehicleSeat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/VehicleSeat.md).

When a character comes into contact with a seat, they are attached to the
seat and a sitting animation plays. For more information on this, see the
[Seat](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Seat.md) page.

- If the character is sitting down, the `active` parameter will be
  **true** and `currentSeatPart` will be the seat they are currently
  sitting in.
- If the character got up from a seat, the `active` parameter will be
  **false** and `currentSeatPart` will be `nil`.

See also:

- [Humanoid.Sit](Sit%20-%20property.md), which indicates if a Humanoid is currently sitting
- [Humanoid.SeatPart](SeatPart%20-%20property.md), which indicates the seat a Humanoid is
  currently sitting in, if any.

### Parameters

**active** — `boolean`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

True if the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) is sitting down.

**currentSeatPart** — `BasePart` — [BasePart](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/BasePart.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The seat the [Humanoid](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Humanoid.md) is sat in if it is sitting down.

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

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "finding-a-player-s-seat"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Humanoid.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/Humanoid#Seated) · [Exact member record](../../../Records/Members/2944d218bebe65da3dd3.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
