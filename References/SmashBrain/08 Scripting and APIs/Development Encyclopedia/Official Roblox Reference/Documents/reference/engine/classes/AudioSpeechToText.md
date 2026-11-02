---
title: AudioSpeechToText — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioSpeechToText.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioSpeechToText.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioSpeechToText

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioSpeechToText.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Converts spoken audio into text.


[AudioSpeechToText](AudioSpeechToText.md) is used to convert speech audio into text. This
class provides a single **Input** pin that can be connected to other pins via
[Wires](Wire.md).

Roblox uses the following formula to throttle requests for this API based on
the number of players in your experience:
`max requests per minute per experience = 1 + (5 * number_of_concurrent_users)`.
You can purchase additional usage using
[Extended Services](../../../cloud-services/extended-services.md).

For more information, see
[Speech-to-text](../../../audio/objects.md#speech-to-text).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

**Code Samples:** ["audio-wiring---speech-to-text"]

## Properties

### AudioSpeechToText.Enabled

Whether the [AudioSpeechToText](AudioSpeechToText.md) object is enabled for processing
input audio into text.


Whether the [AudioSpeechToText](AudioSpeechToText.md) object is enabled for processing
input audio into text.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioSpeechToText.Text

The text resulting from the conversion of speech audio.


The text resulting from the conversion of speech audio.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioSpeechToText.VoiceDetected

Whether the [AudioSpeechToText](AudioSpeechToText.md) object is detecting speech in the
incoming audio signal.


Whether the [AudioSpeechToText](AudioSpeechToText.md) object is detecting speech in the
incoming audio signal. [AudioSpeechToText](AudioSpeechToText.md) records the speech audio
until it ceases or until a maximum amount of 10 seconds has been recorded.
Then it converts the recorded audio into text.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioSpeechToText:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioSpeechToText](AudioSpeechToText.md) has one "Input" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioSpeechToText:GetInputPins

Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.TargetName](Wire.md) to connect to this instance via its
[Wire.TargetInstance](Wire.md) property.


Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.TargetName](Wire.md) to connect to this instance via its
[Wire.TargetInstance](Wire.md) property.

For [AudioSpeechToText](AudioSpeechToText.md), this is `Input` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioSpeechToText:GetOutputPins

Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.SourceName](Wire.md) to connect to this instance via its
[Wire.SourceInstance](Wire.md) property.


Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.SourceName](Wire.md) to connect to this instance via its
[Wire.SourceInstance](Wire.md) property.

For [AudioSpeechToText](AudioSpeechToText.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioSpeechToText.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioSpeechToText](AudioSpeechToText.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioSpeechToText](AudioSpeechToText.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioSpeechToText](AudioSpeechToText.md) that the [Wire](Wire.md)
targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioSpeechToText](AudioSpeechToText.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiospeechtotext) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
