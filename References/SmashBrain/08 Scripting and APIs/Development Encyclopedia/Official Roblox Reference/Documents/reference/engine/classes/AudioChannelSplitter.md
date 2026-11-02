---
title: AudioChannelSplitter — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioChannelSplitter.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelSplitter.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioChannelSplitter

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioChannelSplitter.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Splits an audio stream into component channels so that each can be processed
independently.


[AudioChannelSplitter](AudioChannelSplitter.md) splits an audio stream into component channels so
that each can be processed independently. It provides one **Input** pin, one
combined **Output** pin, as well as the following secondary output pins, all
of which can be connected to/from by [Wires](Wire.md): **Left**, **Right**,
**Center**, **SurroundLeft**, **SurroundRight**, **Sub**, **BackLeft**,
**BackRight**, **TopLeft**, **TopRight**, **TopBackLeft**, and
**TopBackRight**.

[Upstream media: Diagram showing position of all potential channels.](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/engine-api/enums/AudioChannelLayout/Surround_7_1_4.jpg)


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

**Code Samples:** ["audio-wiring---splitting-mixing"]

## Properties

### AudioChannelSplitter.Layout

Controls the input channel layout to be split from.


Controls the input channel layout to be split from. When changed, all
audio streams prior to this channel splitter's input may need to be
up-mixed (widened to at least as many channels as the input requires).

The **Output** pin produces a copy of the stream wired to **Input** but,
depending on the value of [AudioChannelSplitter.Layout](AudioChannelSplitter.md):

- For [Mono](../enums/AudioChannelLayout.md), the **Center** pin produces an
  audio stream.
- For [Stereo](../enums/AudioChannelLayout.md), the **Left** and **Right**
  pins produce audio streams.
- For [Quad](../enums/AudioChannelLayout.md), the **Left**, **Right**,
  **BackLeft**, and **BackRight** pins produce audio streams.
- [Surround_5](../enums/AudioChannelLayout.md) is the same as `Quad`,
  plus **Center** produces an audio stream.
- [Surround_5_1](../enums/AudioChannelLayout.md) is the same as
  `Surround_5`, plus **Sub** produces an audio stream.
- [Surround_7_1](../enums/AudioChannelLayout.md) is the same as
  `Surround_5_1`, plus **SurroundLeft** and **SurroundRight** produce
  audio streams.
- For [Surround_7_1_4](../enums/AudioChannelLayout.md), all
  secondary output pins produce audio streams.


**Type:** AudioChannelLayout

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioChannelSplitter:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. For [AudioChannelSplitter](AudioChannelSplitter.md), this can be one "Input" pin or a
number of output pins - see [AudioChannelSplitter.GetInputPins](AudioChannelSplitter.md) for
a full list.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioChannelSplitter:GetInputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.TargetName](Wire.md)
to connect to this instance via its [Wire.TargetInstance](Wire.md) property.

For [AudioChannelSplitter](AudioChannelSplitter.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioChannelSplitter:GetOutputPins

Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.


Gets the list of pins that [Wire](Wire.md) can use in [Wire.SourceName](Wire.md)
to connect to this instance via its [Wire.SourceInstance](Wire.md) property.

For [AudioChannelSplitter](AudioChannelSplitter.md), these are:

- `"Output"`
- `"Left"`
- `"Right"`
- `"Center"`
- `"SurroundLeft"`
- `"SurroundRight"`
- `"BackLeft"`
- `"BackRight"`
- `"Sub"`
- `"TopLeft"`
- `"TopRight"`
- `"TopBackLeft"`
- `"TopBackRight"`


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioChannelSplitter.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioChannelSplitter](AudioChannelSplitter.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioChannelSplitter](AudioChannelSplitter.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioChannelSplitter](AudioChannelSplitter.md) that the [Wire](Wire.md)
targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioChannelSplitter](AudioChannelSplitter.md) and the
other instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiochannelsplitter) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
