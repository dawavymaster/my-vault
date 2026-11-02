---
title: HapticEffect — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/HapticEffect.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticEffect.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# HapticEffect

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HapticEffect.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

An object that provides waveform-based haptic feedback (vibrations and
rumbles) on supported controllers and mobile devices.


Modern controllers and devices have motors built‑in to provide haptic
feedback. Adding rumbles and vibrations can provide subtle feedback that is
hard to convey through visuals or audio.

Roblox supports haptics for the following devices:

- Android and iOS phones supporting haptics including most iPhone, Pixel, and
  Samsung Galaxy devices
- PlayStation gamepads
- Xbox gamepads
- Quest Touch controller


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### HapticEffect.Looped

Whether the haptic effect loops continuously.


Whether the haptic effect loops continuously.


**Code Samples:** ["HapticEffect-Looped"]

**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### HapticEffect.Position

Along with [Radius](HapticEffect.md), specifies the impact
position relative to the input device and, effectively, how broadly that
impact effects nearby motors.


Along with [Radius](HapticEffect.md), specifies the impact
position relative to the input device and, effectively, how broadly that
impact effects nearby motors. Note that some gamepads do not have both
"small" and "large" motors, and that "gamepad large left/right" is not
supported on PC.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/HapticEffect/Position-Radius.png)


**Code Samples:** ["HapticEffect-Position"]

**Type:** Vector3

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### HapticEffect.Radius

Along with [Position](HapticEffect.md), specifies the impact
radius relative to the input device and, effectively, how broadly that
impact effects nearby motors.


Along with [Position](HapticEffect.md), specifies the impact
radius relative to the input device and, effectively, how broadly that
impact effects nearby motors. Note that some gamepads do not have both
"small" and "large" motors, and that "gamepad large left/right" is not
supported on PC.

[Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/classes/HapticEffect/Position-Radius.png)


**Code Samples:** ["HapticEffect-Radius"]

**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

### HapticEffect.Type

[HapticEffectType](../enums/HapticEffectType.md) describing the haptic type.


The haptic type, such as [HapticEffectType.GameplayCollision](../enums/HapticEffectType.md) for a
large immediate rumble that dies down quickly. The
[HapticEffectType.Custom](../enums/HapticEffectType.md) value lets you specify a haptic with custom
waveform keys defined through
[SetWaveformKeys()](HapticEffect.md).


**Type:** HapticEffectType

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Input"]

## Methods

### HapticEffect:Play

Plays the haptic effect.


Plays the haptic effect.


**Code Samples:** ["HapticEffect-Play"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### HapticEffect:SetWaveformKeys

Defines a custom waveform as a table and applies it to the haptic.

    This method takes in an array of [FloatCurveKey](../datatypes/FloatCurveKey.md) objects.


This method lets you define a custom waveform as a table and apply it to
the haptic. It takes an array of [FloatCurveKey](../datatypes/FloatCurveKey.md) objects, each
constructed with three arguments: **time** in milliseconds, **value**
ranging from `0` (no haptic) to `1` (full intensity), and an
[KeyInterpolationMode](../enums/KeyInterpolationMode.md) that controls how the curve interpolates.
between keys.


**Code Samples:** ["HapticEffect-SetWaveformKeys"]

**Parameters**

- keys (`Array`): An array of [FloatCurveKey](../datatypes/FloatCurveKey.md) objects defining the custom
haptic waveform, where each key specifies a time in milliseconds, an
intensity value from 0 (no haptic) to 1 (full intensity), and an
[KeyInterpolationMode](../enums/KeyInterpolationMode.md) for interpolation between keys.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

### HapticEffect:Stop

Stops the haptic effect.


Stops the haptic effect.


**Code Samples:** ["HapticEffect-Stop"]

**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Input"]

## Events

### HapticEffect.Ended

Fires when the [HapticEffect](HapticEffect.md) has completed playback and stopped.


Fires when the [HapticEffect](HapticEffect.md) has completed playback and stopped.
Note this event will **not** fire for haptics with
[Looped](HapticEffect.md) set to `true` since they continue
playing upon reaching the end. This event will also **not** fire when the
haptic is stopped before playback has completed.

This event is often used to destroy an [HapticEffect](HapticEffect.md) when it has
completed playback.


**Security:** None

**Capabilities:** ["Input"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20G-I.md#hapticeffect) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
