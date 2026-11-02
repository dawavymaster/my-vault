---
title: AudioChorus — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioChorus.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChorus.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioChorus

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChorus.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Makes an audio stream sound more voluminous. If applied to a single voice, it
may sound like multiple voices.


[AudioChorus](AudioChorus.md) makes an audio stream sound more voluminous. It provides
one **Input** pin and one **Output** pin which can be connected to/from by
[Wires](Wire.md).

[AudioChorus](AudioChorus.md) is implemented by duplicating the input stream and
modulating the pitch of several delayed copies so that the overall result
sounds like a cloud of streams. If applied to a single voice, it may sound
like multiple voices.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### AudioChorus.Bypass

Whether audio streams are passed-through unaffected by this effect.


If `true`, audio streams are passed-through unaffected by this effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioChorus.Depth

Controls the maximum delay time of the copied streams in the chorus
effect.


Controls how strong the chorus effect is by changing the maximum delay
time of the copy streams. Ranges from 0 to 1 which corresponds to 0 to 100
milliseconds of maximum delay.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioChorus.Mix

Controls the balance of plain input stream to modified output stream.


Controls the balance of plain input stream to modified output stream.
Ranges from 0 to 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioChorus.Rate

Controls the rate of pitch modulations.


Frequency controlling the rate of pitch modulations, in hertz. Ranges from
0 to 20.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioChorus:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioChorus](AudioChorus.md) has one "Input" pin and one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioChorus:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioChorus](AudioChorus.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioChorus:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioChorus](AudioChorus.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioChorus.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioChorus](AudioChorus.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioChorus](AudioChorus.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioChorus](AudioChorus.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioChorus](AudioChorus.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiochorus) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
