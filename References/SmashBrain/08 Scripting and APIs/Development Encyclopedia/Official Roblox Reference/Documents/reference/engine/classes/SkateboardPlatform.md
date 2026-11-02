---
title: SkateboardPlatform — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SkateboardPlatform.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardPlatform.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SkateboardPlatform

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SkateboardPlatform.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A SkateboardPlatform can be used to create a skateboard. When characters get
on a skateboard, they are stuck to it until they press the escape key. Until
then, the character uses skateboard animations and travels faster than a
walking character.


A SkateboardPlatform can be used to create a skateboard. When characters get
on a skateboard, they are stuck to it until they press the escape key. Until
then, the character uses skateboard animations and travels faster than a
walking character.


**Inherits:** [Part](Part.md)

**Tags:** ["Deprecated"]

**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer supported
by Roblox. Developers looking to create skateboards or similar vehicles are
advised to program their own systems. Additionally, the `Class.VehicleSeat`
object can be used to quickly create simple vehicles.


**Memory Category:** BaseParts

## Properties

### SkateboardPlatform.Controller

The SkateboardPlatform's active SkateboardController.


The SkateboardPlatform's active SkateboardController.


**Type:** SkateboardController

**Tags:** ["ReadOnly", "NotReplicated"]

**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### SkateboardPlatform.ControllingHumanoid

The [Humanoid](Humanoid.md) that is controlling the SkateboardPlatform.


The [Humanoid](Humanoid.md) that is controlling the SkateboardPlatform.


**Type:** Humanoid

**Tags:** ["ReadOnly", "NotReplicated"]

**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Basic"]

### SkateboardPlatform.Steer

The direction of movement, tied to the keys A and D. Must be 1 (right), 0
(straight), or -1 (left). Will refresh back to 0 unless constantly set.


The direction of movement, tied to the keys A and D. Must be 1 (right), 0
(straight), or -1 (left). Will refresh back to 0 unless constantly set.


**Type:** int

**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SkateboardPlatform.StickyWheels

If true, wheels won't roll without user input.


If true, wheels won't roll without user input.


**Type:** boolean

**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### SkateboardPlatform.Throttle

The direction of movement, tied to the keys W and S. Must be an integer 1
(forward), 0 (null), or -1 (reverse). Will refresh back to 0 unless
constantly set.


The direction of movement, tied to the keys W and S. Must be an integer 1
(forward), 0 (null), or -1 (reverse). Will refresh back to 0 unless
constantly set.


**Type:** int

**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Control

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

## Methods

### SkateboardPlatform:ApplySpecificImpulse

Adds ''impulseWorld'' to the SkateboardPlatform's
[BasePart.Velocity](BasePart.md).


Adds ''impulseWorld'' to the SkateboardPlatform's
[BasePart.Velocity](BasePart.md).


**Parameters**

- impulseWorld (`Vector3`): 

**Returns**

- result (`()`): 

**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Basic"]

## Events

### SkateboardPlatform.Equipped

Fired when the skateboard is equipped.


Fired when the skateboard is equipped.


**Parameters**

- humanoid (`Instance`): The [Humanoid](Humanoid.md) associated with the character equipping the
skateboard.


- skateboardController (`Instance`): The [SkateboardController](SkateboardController.md).


**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** None

**Capabilities:** ["Basic"]

### SkateboardPlatform.equipped

**Parameters**

- humanoid (`Instance`): 

- skateboardController (`Instance`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated event is a variant of `Class.SkateboardPlatform.Equipped`
which has also been deprecated. Neither event should be used in new work.


**Security:** None

**Capabilities:** ["Basic"]

### SkateboardPlatform.MoveStateChanged

Fired when the SkateboardPlatform's
[SkateboardPlatform.ControllingHumanoid](SkateboardPlatform.md) changes the force being
used on the SkateboardPlatform.


Fired when the SkateboardPlatform's
[SkateboardPlatform.ControllingHumanoid](SkateboardPlatform.md) changes the force being
used on the SkateboardPlatform.


**Parameters**

- newState (`MoveState`): The new [MoveState](../enums/MoveState.md).


- oldState (`MoveState`): The old [MoveState](../enums/MoveState.md).


**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** None

**Capabilities:** ["Basic"]

### SkateboardPlatform.Unequipped

Fired whenever the skateboard is unequipped.


Fired whenever the skateboard is unequipped.


**Parameters**

- humanoid (`Instance`): The [Humanoid](Humanoid.md) associated with the character that unequipped the
skateboard.


**Deprecation Message:** The SkateboardPlatform object has been deprecated and is no longer
supported by Roblox. Developers looking to create skateboards or similar
vehicles are advised to program their own systems. Additionally, the
`Class.VehicleSeat` object can be used to quickly create simple vehicles.


**Security:** None

**Capabilities:** ["Basic"]

### SkateboardPlatform.unequipped

**Parameters**

- humanoid (`Instance`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This deprecated event is a variant of
`Class.SkateboardPlatform.Unequipped` which has also been deprecated.
Neither event should be used in new work.


**Security:** None

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#skateboardplatform) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
