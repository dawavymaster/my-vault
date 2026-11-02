---
title: AudioEcho — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioEcho.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEcho.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioEcho

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEcho.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Overlays delayed copies of audio streams.


[AudioEcho](AudioEcho.md) overlays delayed copies of audio streams. It provides one
**Input** pin and one **Output** pin which can be connected to/from by
[Wires](Wire.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### AudioEcho.Bypass

Whether audio streams are passed-through unaffected by this effect.


If `true`, audio streams are passed-through unaffected by this effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEcho.DelayTime

The amount of time between echoes.


The amount of time between echoes, in seconds. Ranges from 0.001 to 5.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEcho.DryLevel

Gain level determining how loud the original, unaltered audio stream will
be.


Gain level, in decibels, determining how loud the original, unaltered
audio stream will be. Ranges from -80 to 10.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEcho.Feedback

How slowly echoes fade away.


Determines how slowly echoes fade away, with a range of 0 to 1. A value of
0 means that only a single echo is heard, whereas a value of 1 means that
old echoes never fully disappear.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEcho.RampTime

The time taken to interpolate between
[DelayTime](AudioEcho.md) values.


The time, in seconds, the [AudioEcho](AudioEcho.md) takes to interpolate between
different [DelayTime](AudioEcho.md) values, when changed. This
can be used to smooth out changes in the
[DelayTime](AudioEcho.md), or create a pitch bend effect when
the [DelayTime](AudioEcho.md) is modified at a constant rate.
Ranges from 0 to 60000.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEcho.WetLevel

Gain level determining how loud the echoed stream will be.


Gain level, in decibels, determining how loud the echoed stream will be.
Ranges from -80 to 10.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioEcho:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioEcho](AudioEcho.md) has one "Input" pin and one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEcho:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioEcho](AudioEcho.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEcho:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioEcho](AudioEcho.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioEcho.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioEcho](AudioEcho.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioEcho](AudioEcho.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioEcho](AudioEcho.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioEcho](AudioEcho.md) and the other instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audioecho) — 10 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
