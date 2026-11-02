---
title: AudioGate — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioGate.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioGate.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioGate

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioGate.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Mutes audio streams that fall below a certain volume threshold.


[AudioGate](AudioGate.md) behaves like a noise gate, muting audio streams when their
volume drops below a specified [Threshold](AudioGate.md). It is
useful for removing background noise from microphone input or cleaning up
audio tracks. It provides one **Input** pin and one **Output** pin which can
be connected to/from by [Wires](Wire.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### AudioGate.Attack

Controls how long it takes for the gate to open when the signal level
rises above the [Threshold](AudioGate.md).


The duration, in seconds, over which the gate will unmute the audio stream
when the signal level rises above the
[Threshold](AudioGate.md). Ranges from 0.001 to 5.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioGate.Bypass

Whether audio streams are passed-through unaffected by this effect.


If `true`, audio streams are passed-through unaffected by this effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioGate.Release

Controls how long it takes for the gate to close when the signal level
drops below the [Threshold](AudioGate.md).


The duration, in seconds, over which the gate will mute the audio stream
when the signal level drops below the
[Threshold](AudioGate.md). Ranges from 0.001 to 5.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioGate.Threshold

The gain value(s) around which the gate opens and closes.


The gain value(s), in decibels, at which the gate will transition from
being closed (i.e. muted) to being open (i.e. unmuted).

[AudioGate.Threshold](AudioGate.md) is a `NumberRange` with a "low" and a
"high" threshold. The gate starts out muted - when the input stream's
volume rises above the "high" threshold, the gate will unmute the audio
stream over the course of [Attack](AudioGate.md) seconds. If the
input stream's volume then dips below the "low" threshold, the gate will
mute the audio stream over the course of [Release](AudioGate.md)
seconds. The two "low" and "high" thresholds create a hysteresis region to
prevent the gate from opening and closing very rapidly.

Ranges from -80 to 30, and defaults to -36 (low) and -24 (high).


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioGate:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioGate](AudioGate.md) has one "Input" pin and one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioGate:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioGate](AudioGate.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioGate:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioGate](AudioGate.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioGate.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioGate](AudioGate.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioGate](AudioGate.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioGate](AudioGate.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioGate](AudioGate.md) and the other instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiogate) — 8 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
