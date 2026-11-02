---
title: HumanoidStateType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/HumanoidStateType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HumanoidStateType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HumanoidStateType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/HumanoidStateType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Describes the physics control states within the Humanoid.


Identifies, reads and sets the physics control state of a [Humanoid](../classes/Humanoid.md).
[Humanoid:GetState()](../classes/Humanoid.md) and [Humanoid:ChangeState()](../classes/Humanoid.md) methods, as
well as the [Humanoid.StateChanged](../classes/Humanoid.md) event currently use this Enum.

Some states only allow manual setting, and allow a developer to make the
Humanoid relinquish control of its character.

When altering the Humanoid of a player, this should be done from a
[LocalScript](../classes/LocalScript.md) ran by that player on their local client. Certain states
only work when set by the owner process (client or server). (Dead for example)


## Items

### FallingDown

The Humanoid has been tripped, and will attempt to get up in a few
moments.


**Value:** 0

### Ragdoll

(Deprecated) The Humanoid has been hit by a fast moving object
(uncontrolled falling). _The Humanoid can recover from this._ This state
has to be set and unset manually using [Humanoid:ChangeState()](../classes/Humanoid.md).


**Value:** 1

### GettingUp

The Humanoid is getting back on their feet after FallingDown or Ragdoll.


**Value:** 2

### Jumping

The Humanoid just jumped. (Check [Humanoid.Jump](https://create.roblox.com/docs/reference/engine/classes/Humanoid.md%29). This state lasts
only briefly. This state normally transitions into either Landed, if on
the ground, or Freefall, if still in the air.


**Value:** 3

### Swimming

The Humanoid is currently swimming in [Terrain](../classes/Terrain.md) water.


**Value:** 4

### Freefall

The Humanoid is currently freefalling (jumped from a height or fell off a
ledge).


**Value:** 5

### Flying

When set, the Humanoid won't be animated, as with the
[Humanoid.PlatformStand](../classes/Humanoid.md) property. This state lasts as long as the
player flies.


**Value:** 6

### Landed

The Humanoid touched the ground after a Freefall. This state lasts only
briefly.


**Value:** 7

### Running

Currently running while on the ground.


**Value:** 8

### RunningNoPhysics

(Deprecated) Currently running and not near other physical objects.


**Value:** 10

### StrafingNoPhysics

Not currently used with default Humanoid. Cannot be set with
[Humanoid:ChangeState()](../classes/Humanoid.md).


**Value:** 11

### Climbing

The Humanoid is climbing (e.g. up a [TrussPart](../classes/TrussPart.md) or ladder).


**Value:** 12

### Seated

The Humanoid is currently sitting in a Seat or VehicleSeat. Check the
[Humanoid.Sit](../classes/Humanoid.md) property.


**Value:** 13

### PlatformStanding

The Humanoid is platformstanding. Check the [Humanoid.PlatformStand](../classes/Humanoid.md)
property.


**Value:** 14

### Dead

The Humanoid died. Changing a Humanoid's state to this state will kill it.


**Value:** 15

### Physics

The Humanoid doesn't apply any force on its own and will not automatically
transition to any other state. This state has to be set and unset manually
using [Humanoid:ChangeState()](../classes/Humanoid.md).


**Value:** 16

### None

Unusable placeholder in case an unknown state gets triggered internally.


**Value:** 18

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
