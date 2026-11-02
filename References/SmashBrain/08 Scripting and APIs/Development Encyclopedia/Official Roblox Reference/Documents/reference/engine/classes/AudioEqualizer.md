---
title: AudioEqualizer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioEqualizer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEqualizer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioEqualizer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioEqualizer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Adjusts the frequency content of audio streams.


[AudioEqualizer](AudioEqualizer.md) adjusts the frequency content of audio streams. It
provides one **Input** pin and one **Output** pin which can be connected
to/from by [Wires](Wire.md). [AudioEqualizer](AudioEqualizer.md) has 3 frequency bands
whose gain values can be controlled, and the crossover points between bands
can be moved.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

**Code Samples:** ["audio-wiring---listener-equalization"]

## Properties

### AudioEqualizer.Bypass

Whether audio streams are passed-through unaffected by this effect.


If `true`, audio streams are passed-through unaffected by this effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEqualizer.HighGain

Gain value to be applied to the frequency content of the highest band in
the equalizer.


Gain value, in decibels, to be applied to the frequency content of the
highest band in the equalizer. Ranges from -80 to 10.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEqualizer.LowGain

Gain value to be applied to the frequency content of the lowest band in
the equalizer.


Gain value, in decibels, to be applied to the frequency content of the
lowest band in the equalizer. Ranges from -80 to 10.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEqualizer.MidGain

Gain value to be applied to the frequency content of the middle band in
the equalizer.


Gain value, in decibels, to be applied to the frequency content of the
middle band in the equalizer. Ranges from -80 to 10.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioEqualizer.MidRange

The frequency range of the band influenced by
[MidGain](AudioEqualizer.md).


The frequency range in hertz of the band influenced by
[MidGain](AudioEqualizer.md). The lower value of the range
determines the crossover frequency between the low and mid bands. The
higher value of the range determines the crossover frequency between the
mid and high bands. Both crossover frequencies range from 200 to 20,000.


**Type:** NumberRange

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioEqualizer:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioEqualizer](AudioEqualizer.md) has one "Input" pin and one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEqualizer:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioEqualizer](AudioEqualizer.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioEqualizer:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioEqualizer](AudioEqualizer.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioEqualizer.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioEqualizer](AudioEqualizer.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioEqualizer](AudioEqualizer.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioEqualizer](AudioEqualizer.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioEqualizer](AudioEqualizer.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audioequalizer) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
