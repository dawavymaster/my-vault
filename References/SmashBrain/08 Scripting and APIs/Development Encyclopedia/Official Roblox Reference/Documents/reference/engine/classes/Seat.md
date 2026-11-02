---
title: Seat — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Seat.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Seat.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Seat

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Seat.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A type of [BasePart](BasePart.md) that characters can 'sit' in. When a character
touches an enabled Seat object, it will be attached to the part by a
[Weld](Weld.md) and the default character scripts will play a sitting animation.


A type of [BasePart](BasePart.md) that a player character can 'sit' in. When a
character touches an enabled Seat object, it will be attached to the part by a
[Weld](Weld.md) and the default character scripts will play a sitting animation.

## How do Seats work?

When a model containing a [Humanoid](Humanoid.md) and a [BasePart](BasePart.md) called
'HumanoidRootPart' (generally a player character) touches a seat, a
[Weld](Weld.md) is created between the seat and the part. The
[C0](JointInstance.md) and [C1](JointInstance.md) properties are
configured so that the character is welded 2 studs above the seat. This weld
is named 'SeatWeld' and parented to the seat.

When sitting the [Seat.Occupant](Seat.md) property is set to the [Humanoid](Humanoid.md)
that is 'sitting' in the seat. Furthermore the [Humanoid.SeatPart](Humanoid.md)
property of the humanoid is set to the seat.

A character can also be forced to sit in a seat using the [Seat:Sit()](Seat.md)
function.

There are two ways for a character to get out of a seat. When a player jumps,
they are removed from the seat. However this can also be done manually by
destroying the seat weld, for example:

    seat:FindFirstChild("SeatWeld"):Destroy()

Note seats have a cooldown (currently 3 seconds) that is on a per-character
per-seat basis. This means once a character has gotten out of a seat they
cannot sit back on the same seat for 3 seconds. This cooldown behavior may
change and should not be relied upon by developers.

## What can Seats be used for?

Seats have a diverse range of uses, ranging from the obvious to the more
unconventional.

- Creating chairs or benches without the need for any programming
- Allowing characters to 'sit' in moving objects such as vehicles without
  getting flung around
- Creating interfaces that are controlled by the character in the seat using
  the [Seat.Occupant](Seat.md) property


**Inherits:** [Part](Part.md)

**Memory Category:** BaseParts

**Code Samples:** ["Seat-Occupant"]

## Properties

### Seat.Disabled

Whether or not the seat is usable. If set to true, the seat will act as a
normal part.


Whether or not the seat is usable. If set to true, the seat will act as a
normal part.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

### Seat.Occupant

The humanoid that is sitting in the seat.


The humanoid that is sitting in the seat


**Type:** Humanoid

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic", "AvatarBehavior"]

**Simulationaccess:** true

## Methods

### Seat:Sit

Forces the character with the specified [Humanoid](Humanoid.md) to sit in the
Seat.


Forces the character with the specified [Humanoid](Humanoid.md) to sit in the
Seat.


**Parameters**

- humanoid (`Instance`): The [Humanoid](Humanoid.md) being forced to sit in the `Seat`.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic", "AvatarBehavior"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)
