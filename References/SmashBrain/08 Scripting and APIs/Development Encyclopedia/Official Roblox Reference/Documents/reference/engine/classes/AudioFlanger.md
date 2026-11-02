---
title: AudioFlanger — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioFlanger.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioFlanger.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioFlanger

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioFlanger.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Imparts a whooshing or sweeping sound on audio streams.


[AudioFlanger](AudioFlanger.md) imparts a whooshing or sweeping sound on audio streams by
overlaying a delayed copy of the input stream and modulating the pitch of the
copy. It provides one **Input** pin and one **Output** pin which can be
connected to/from by [Wires](Wire.md).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### AudioFlanger.Bypass

Whether audio streams are passed-through unaffected by this effect.


If `true`, audio streams are passed-through unaffected by this effect.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioFlanger.Depth

Controls how strong the pitch modulation of the flanger is.


Controls how strong the pitch modulation of the flanger is. Ranges from
0.01 to 1 which determines the maximum delay time of the modulated signal.
A value of 1 corresponds to 10 milliseconds of maximum delay; beyond this,
the modulated signal would begin to sound more like an echo than a flange.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioFlanger.Mix

Controls the balance of plain input stream to modified output stream.


Controls the balance of plain input stream to modified output stream.
Ranges from 0 to 1.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioFlanger.Rate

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

### AudioFlanger:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioFlanger](AudioFlanger.md) has one "Input" pin and one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioFlanger:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioFlanger](AudioFlanger.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioFlanger:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioFlanger](AudioFlanger.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioFlanger.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioFlanger](AudioFlanger.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioFlanger](AudioFlanger.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioFlanger](AudioFlanger.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioFlanger](AudioFlanger.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audioflanger) — 7 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
