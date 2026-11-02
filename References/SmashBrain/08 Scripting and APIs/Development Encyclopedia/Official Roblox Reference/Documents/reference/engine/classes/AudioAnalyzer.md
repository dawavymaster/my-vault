---
title: AudioAnalyzer — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioAnalyzer.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioAnalyzer.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioAnalyzer

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioAnalyzer.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Takes measurements from audio streams that are connected to it via one or more
[Wires](Wire.md).


[AudioAnalyzer](AudioAnalyzer.md) takes measurements from audio streams that are wired to
it through [Wire](Wire.md). It provides a single **Input** pin but does not
produce any output streams. Note that all audio processing is disabled on the
server in order to conserve resources; Properties and methods of
[AudioAnalyzer](AudioAnalyzer.md) return empty or zero results when used from server
scripts.


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

## Properties

### AudioAnalyzer.PeakLevel

The loudest volume observed during the last audio buffer.


The loudest volume observed during the last audio buffer. This property
changes more often than the framerate and does not fire changed events. On
the server, this property is always `0`.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Metering

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

### AudioAnalyzer.RmsLevel

The root-mean-square average volume observed during the last audio buffer.


The root-mean-square average volume observed during the last audio buffer.
This property is generally more stable than
[PeakLevel](AudioAnalyzer.md) but it may not capture momentary
volume spikes. This property changes more often than the framerate and
does not fire changed events. On the server, this property is always `0`.


**Type:** float

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Metering

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

### AudioAnalyzer.SpectrumEnabled

Enables usage of [GetSpectrum](AudioAnalyzer.md).


Enables usage of [GetSpectrum()](AudioAnalyzer.md). If
`false`, [GetSpectrum()](AudioAnalyzer.md) returns an empty
array, but the CPU overhead of the [AudioAnalyzer](AudioAnalyzer.md) is dramatically
reduced. This means that if you are only analyzing the **volume** of an
audio stream, you can disable this property to improve performance.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Metering

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioAnalyzer.WindowSize

Controls the resolution and timeliness of
[GetSpectrum](AudioAnalyzer.md).


Controls the size of arrays returned by
[GetSpectrum()](AudioAnalyzer.md). Larger windows contain
more data (so more-accurate frequency responses) but change less often.


**Type:** AudioWindowSize

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioAnalyzer:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioAnalyzer](AudioAnalyzer.md) has one "Input" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioAnalyzer:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioAnalyzer](AudioAnalyzer.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioAnalyzer:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioAnalyzer](AudioAnalyzer.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioAnalyzer:GetSpectrum

Returns the frequency spectrum of the last audio buffer.


Returns the frequency spectrum of the last audio buffer, as an array of
numbers. The elements of the array are root-mean-square volume levels,
evenly spaced from 0 hertz to 24,000 hertz. If any of the analyzer's
inputs come from an [AudioDeviceInput](AudioDeviceInput.md), or this method is used from
a server script, it returns an empty array.


**Returns**

- result (`Array`): A table of numbers representing the amplitude levels of various
frequencies of audio within the last buffer, or an empty table if a
spectrum cannot be obtained.


**Tags:** ["CustomLuaState"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioAnalyzer.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioAnalyzer](AudioAnalyzer.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioAnalyzer](AudioAnalyzer.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioAnalyzer](AudioAnalyzer.md) that the [Wire](Wire.md) targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioAnalyzer](AudioAnalyzer.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audioanalyzer) — 9 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
