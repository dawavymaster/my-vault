---
title: ControllerBase — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/ControllerBase.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerBase.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# ControllerBase

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/ControllerBase.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Abstract base class for the controllers that a [ControllerManager](ControllerManager.md) uses
to move its character.


[ControllerBase](ControllerBase.md) is the abstract base class for the controllers that a
[ControllerManager](ControllerManager.md) uses to move its assigned character:
[GroundController](GroundController.md), [AirController](AirController.md), [SwimController](SwimController.md), and
[ClimbController](ClimbController.md). Each controller is parented to a
[ControllerManager](ControllerManager.md) and supplies the movement and balance behavior for
one locomotion state, and the manager activates one controller at a time. This
class isn't created directly; instead create one of its derived controllers.
It defines the balance and movement properties shared by all of them.


**Inherits:** [Instance](Instance.md)

**Descendants:** [AirController](AirController.md), [ClimbController](ClimbController.md), [GroundController](GroundController.md), [SwimController](SwimController.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### ControllerBase.Active

Whether this controller is currently the active controller of its
[ControllerManager](ControllerManager.md).


Indicates whether this controller is the one currently driving its parent
[ControllerManager](ControllerManager.md). The manager activates the controller referenced
by its [ControllerManager.ActiveController](ControllerManager.md) property and sets that
controller's `Active` to `true`; when the controller is no longer the
active one, it is deactivated and `Active` returns to `false`. This
property is read-only and defaults to `false`.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": false}

**Simulationaccess:** true

### ControllerBase.BalanceRigidityEnabled

Whether the controller holds its balance orientation rigidly instead of
with a spring response.


Controls how the controller keeps its character oriented while active.
When `false` (the default), the balance constraint is compliant and
corrects orientation with a spring-damper response tuned by the
controller's balance properties, such as its balance torque and balance
speed. When `true`, the constraint instead holds the target orientation
rigidly, and those balance-tuning properties no longer apply. Defaults to
`false`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Balance

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

### ControllerBase.MoveSpeedFactor

The value multiplied by the [ControllerManager.BaseMoveSpeed](ControllerManager.md).


The value multiplied by the [ControllerManager.BaseMoveSpeed](ControllerManager.md) to
determine the final desired linear velocity while this controller is
active.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Movement

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#controllerbase) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
