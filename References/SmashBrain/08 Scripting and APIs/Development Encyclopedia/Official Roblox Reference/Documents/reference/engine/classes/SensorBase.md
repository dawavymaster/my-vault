---
title: SensorBase — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/SensorBase.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# SensorBase

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/SensorBase.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An abstract class for various sensor instance types.


A [SensorBase](SensorBase.md) is an instance that, when parented to a [BasePart](BasePart.md),
outputs additional data about the world around that part. Often, other systems
will consume the sensor's output data.


**Inherits:** [Instance](Instance.md)

**Descendants:** [AtmosphereSensor](AtmosphereSensor.md), [BuoyancySensor](BuoyancySensor.md), [ControllerSensor](ControllerSensor.md), [FluidForceSensor](FluidForceSensor.md)

**Tags:** ["NotCreatable"]

**Memory Category:** Instances

## Properties

### SensorBase.UpdateType

Determines how the sensor will update its output data.


Determines how the sensor will update its output data.

With [SensorUpdateType.OnRead](../enums/SensorUpdateType.md), internal sensor logic is run so that
the output properties are always up to date. In this mode, the sensor will
only run if you read the properties and they are currently outdated.

With [SensorUpdateType.Manual](../enums/SensorUpdateType.md), the output properties will never
change. Instead, you can write your own scripts to set the output
properties as you like.


**Type:** SensorUpdateType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Settings

**Serialization:** {"can_load": true, "can_save": true}

**Simulationaccess:** true

## Methods

### SensorBase:Sense

Recomputes the sensor's output properties immediately.


Recomputes the sensor's output properties immediately.

This method is deprecated and should not be used in new work. When
[UpdateType](SensorBase.md) is [SensorUpdateType.OnRead](../enums/SensorUpdateType.md)
(the default), the sensor recalculates its output properties automatically
the next time you read them, so calling this method is unnecessary. When
[UpdateType](SensorBase.md) is
[SensorUpdateType.Manual](../enums/SensorUpdateType.md), the outputs are never recomputed
automatically; set the output properties yourself rather than calling this
method.


**Returns**

- result (`()`): 

**Tags:** ["Deprecated"]

**Deprecation Message:** This method should not be used in new work.


**Security:** None

**Thread Safety:** Unsafe

## Events

### SensorBase.OnSensorOutputChanged

Fires when one of the sensor's output properties changes value.


Fires when one of the sensor's output properties changes value. The event
carries no arguments; read the relevant output property to get its new
value.

A sensor only recomputes its outputs while
[UpdateType](SensorBase.md) is [SensorUpdateType.OnRead](../enums/SensorUpdateType.md)
(the default), so with the default update type this event fires as the
outputs are recalculated on read. When
[UpdateType](SensorBase.md) is
[SensorUpdateType.Manual](../enums/SensorUpdateType.md), the outputs — and therefore this event —
change only when you set the output properties yourself.


**Security:** None

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20Q-S.md#sensorbase) — 3 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
