---
title: AudioReverb — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioReverb.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioReverb.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioReverb

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioReverb.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Reverberates audio streams.


[AudioReverb](AudioReverb.md) reverberates audio streams, modeling the natural echoes of
a room or enclosed space. It provides one **Input** pin and one **Output** pin
which can be connected to/from by [Wires](Wire.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### AudioReverb.Bypass

Whether audio streams are passed-through unaffected by this effect.


If `true`, audio streams are passed-through unaffected by this effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.DecayRatio

Controls how quickly high frequency sound decays compared to the overall
reverb.


A ratio of high frequency decay time to total decay time, where high
frequencies are determined to be anything above
[ReferenceFrequency](AudioReverb.md), in hertz.
Ranges from 0.1 to 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.DecayTime

Controls how long it takes for the reverb to dissipate.


Time, in seconds, that it will take for the reverb to fully decay. Ranges
from 0.1 to 20.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.Density

Controls how many reflections are generated.


A number controlling how many reflections are generated. Ranges from 0.1
to 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.Diffusion

Controls how smooth and reflective the simulated surfaces are.


A number controlling how smooth and reflective the reverb's simulated
surfaces are. Ranges from 0.1 to 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.DryLevel

Gain level determining how loud the original, unaltered audio stream will
be.


Gain level, in decibels, determining how loud the original, unaltered
audio stream will be. Ranges from -80 to 20.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.EarlyDelayTime

Controls the amount of time before reverberation begins .


Time, in seconds, before any reverberation begins. Ranges from 0 to 0.3.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.HighCutFrequency

Frequency above which sound is filtered out of the reverb.


Frequency, in hertz, which acts as a cutoff for a low-pass filter. Any
audio that has a higher frequency than this is excluded from the reverb.
Ranges from 20 to 20,000.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.LateDelayTime

Time, following early delays, before diffuse reverberations begin.


Time in seconds, following early delays, before diffuse reverberations
begin. Ranges from 0 to 0.1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.LowShelfFrequency

Frequency below which audio can be boosted or reduced in the reverb.


Frequency, in hertz, below which audio can be boosted or reduced in the
reverb via [LowShelfGain](AudioReverb.md). Ranges from 20
to 20,000.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.LowShelfGain

Controls the presence of low frequency content in the reverb.


Gain level, in decibels, that controls the presence of low frequency
content in the reverb. Ranges from -36 to 12.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.ReferenceFrequency

Frequency that separates low frequency decay speeds from high frequency
decay speeds.


Frequency, in hertz, that separates low frequency decay speeds from high
frequency decay speeds. This is used by
[DecayRatio](AudioReverb.md) to determine whether low or high
frequencies decay faster. Ranges from 20 to 20,000.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioReverb.WetLevel

Gain level determining how loud the reverberated stream will be.


Gain level, in decibels, determining how loud the reverberated stream will
be. Ranges from -80 to 20.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioReverb:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioReverb](AudioReverb.md) has one "Input" pin and one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioReverb:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioReverb](AudioReverb.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioReverb:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioReverb](AudioReverb.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioReverb.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioReverb](AudioReverb.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioReverb](AudioReverb.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioReverb](AudioReverb.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioReverb](AudioReverb.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audioreverb) — 17 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
