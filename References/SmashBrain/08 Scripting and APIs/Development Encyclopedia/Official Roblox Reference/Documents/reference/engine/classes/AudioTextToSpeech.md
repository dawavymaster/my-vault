---
title: AudioTextToSpeech — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/AudioTextToSpeech.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# AudioTextToSpeech

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/AudioTextToSpeech.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Plays text as speech audio.


[AudioTextToSpeech](AudioTextToSpeech.md) is used to play text as speech audio. It provides a
single **Output** pin which can be connected to other pins via
[Wires](Wire.md).

Roblox uses the following formula to throttle requests for this API based on
the number of players in your experience:
`max requests per minute per experience = 1 + (6 * number_of_concurrent_users)`.
You can purchase additional usage using
[Extended Services](../../../cloud-services/extended-services.md).

There is also a client-side throttle of 4 requests per second per user.

For a more in-depth look, see
[Text-to-speech](../../../audio/objects.md#text-to-speech).


**Inherits:** [Instance](Instance.md)

**Memory Category:** Internal

**Code Samples:** ["audio-wiring---text-to-speech"]

## Properties

### AudioTextToSpeech.AutoLocalize

Controls whether [AudioTextToSpeech.Text](AudioTextToSpeech.md) is automatically
translated into the player's language and routed to an appropriate voice.


When set to `true`, [AudioTextToSpeech.Text](AudioTextToSpeech.md) is automatically
translated into the player's language and routed to the most appropriate
[AudioTextToSpeech.VoiceId](AudioTextToSpeech.md). For example, if a female voice ID is
used in English, Roblox routes to a female voice for other languages.

Text-to-speech currently supports automatic translation between the
following languages:

- Arabic
- Chinese (Mandarin)
- English
- French
- German
- Hindi
- Italian
- Japanese
- Korean
- Portuguese
- Spanish

Defaults to `true`.


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.IsLoaded

Denotes whether the [AudioTextToSpeech](AudioTextToSpeech.md) object is loaded, buffered,
and ready to play.


Denotes whether the [AudioTextToSpeech](AudioTextToSpeech.md) object is loaded, buffered,
and ready to play. Although uncommon, [AudioTextToSpeech](AudioTextToSpeech.md) objects
may have their assets unloaded at runtime if there is extreme memory
pressure, in which case [IsLoaded](AudioTextToSpeech.md) will
become false.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.IsPlaying

Denotes whether the [AudioTextToSpeech](AudioTextToSpeech.md) object is currently playing.


Denotes whether the [AudioTextToSpeech](AudioTextToSpeech.md) object is currently playing.
This property is read-only, but replicates. To play and stop an
[AudioTextToSpeech](AudioTextToSpeech.md) object at runtime, use the
[Play()](AudioTextToSpeech.md) and
[Pause()](AudioTextToSpeech.md) methods.


**Type:** boolean

**Security:** {"read": "None", "write": "RobloxEngineSecurity"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": false, "can_save": false}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.Looping

Controls whether the [AudioTextToSpeech](AudioTextToSpeech.md) object loops.


Controls whether the [AudioTextToSpeech](AudioTextToSpeech.md) object loops when exceeding
the end of its [TimeLength](AudioTextToSpeech.md).


**Type:** boolean

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.Pitch

Controls the pitch of the generated speech audio, which will be
independent of its speed.


A value in musical semitones. The pitch of the generated speech audio is
shifted from its default value by `AudioTextToSpeech.Pitch` semitones.
Ranges from -12.0 to 12.0.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.PlaybackSpeed

Controls how quickly the speech audio will be played, which controls its
pitch.


Multiplier controlling how quickly the speech audio will be played,
directly controlling its perceived pitch. Ranges from 0 to 20.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.Speed

Controls the speed of the generated speech audio, which will be
independent of its pitch.


Multiplier controlling the speed of the generated speech audio. Ranges
from 0.5 to 2.0.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.Text

The text to be converted into speech audio by [AudioTextToSpeech](AudioTextToSpeech.md).


The text to be converted into speech audio by [AudioTextToSpeech](AudioTextToSpeech.md).
The text has a maximum length of 300 characters.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.TimeLength

Denotes the length of the generated speech audio.


Denotes the generated speech audio in seconds.


**Type:** double

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.TimePosition

Tracks the current position of the playhead within the generated speech
audio.


Tracks and controls the current position of the playhead within the
generated speech audio, in seconds.


**Type:** double

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Playback

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.VoiceId

The voice style to be used by [AudioTextToSpeech](AudioTextToSpeech.md).


The voice style to be used by [AudioTextToSpeech](AudioTextToSpeech.md). A list of
available voices and their corresponding VoiceIds can be found in the
[list of artificial voices](../../../audio/objects.md#list-of-artificial-voices).

Roblox automatically translates [AudioTextToSpeech.Text](AudioTextToSpeech.md) into the
player's language and routes it to an appropriate voice when
[AudioTextToSpeech.AutoLocalize](AudioTextToSpeech.md) is `true`.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Asset

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

### AudioTextToSpeech.Volume

Controls how loudly the generated speech audio will be played.


Volume level which is multiplied onto the output audio stream, controlling
how loudly the generated speech audio will be played. Ranges from 0 to 3.


**Type:** float

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** State

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Audio"]

## Methods

### AudioTextToSpeech:GetConnectedWires

Returns an array of [Wires](Wire.md) that are connected to the specified
pin.


Returns an array of [Wires](Wire.md) that are connected to the specified
pin. [AudioTextToSpeech](AudioTextToSpeech.md) has one "Output" pin.


**Parameters**

- pin (`string`): An input or output pin on this instance


**Returns**

- result (`List<Wire>`): An array of [Wires](Wire.md)


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioTextToSpeech:GetInputPins

Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.TargetName](Wire.md) to connect to this instance via its
[Wire.TargetInstance](Wire.md) property.


Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.TargetName](Wire.md) to connect to this instance via its
[Wire.TargetInstance](Wire.md) property.

For [AudioTextToSpeech](AudioTextToSpeech.md), there are none.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioTextToSpeech:GetOutputPins

Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.SourceName](Wire.md) to connect to this instance via its
[Wire.SourceInstance](Wire.md) property.


Gets the list of pins that a [Wire](Wire.md) can use in
[Wire.SourceName](Wire.md) to connect to this instance via its
[Wire.SourceInstance](Wire.md) property.

For [AudioTextToSpeech](AudioTextToSpeech.md), this is `Output` only.


**Returns**

- result (`Array`): An array of strings representing valid pin names.


**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioTextToSpeech:GetWaveformAsync

Returns a sampling of the waveform data for the generated audio.


Returns a sampling of the waveform data for the generated text-to-speech
audio. This can be used to check the volume of the audio over the course
of its duration without playing it.


**Parameters**

- timeRange (`NumberRange`): The start and end time (in seconds) of the segment to read.


- samples (`int`): The number of samples to return for the specified range.


**Returns**

- result (`Array`): A table of `samples` numbers ranging between -1 and 1 representing the
sampled waveform,


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioTextToSpeech:LoadAsync

Generates speech audio.


A blocking call that begins the generation of speech audio based on the
current parameters. It will yield until the speech generation either
completes or fails. Status is returned by an AssetFetchStatus value.


**Returns**

- result (`AssetFetchStatus`): An [AssetFetchStatus](../enums/AssetFetchStatus.md) — [Success](../enums/AssetFetchStatus.md)
once the speech audio has been generated, or
[Failure](../enums/AssetFetchStatus.md) if generation could not be
completed.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioTextToSpeech:Pause

Pauses the [AudioTextToSpeech](AudioTextToSpeech.md) object wherever its
[TimePosition](AudioTextToSpeech.md) is.


Pauses the [AudioTextToSpeech](AudioTextToSpeech.md) object wherever its
[TimePosition](AudioTextToSpeech.md) is. Replicates from
server to client.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioTextToSpeech:Play

Plays the [AudioTextToSpeech](AudioTextToSpeech.md) from wherever its
[TimePosition](AudioTextToSpeech.md) is.


Plays the [AudioTextToSpeech](AudioTextToSpeech.md) from wherever its
[TimePosition](AudioTextToSpeech.md) is. Replicates from
server to client.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

### AudioTextToSpeech:Unload

Unload the generated speech audio.


Frees resources by unloading the generated speech audio.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Audio"]

## Events

### AudioTextToSpeech.Ended

Fires when the [AudioTextToSpeech](AudioTextToSpeech.md) object has completed playback and
paused.


Fires after the [AudioTextToSpeech](AudioTextToSpeech.md) object has completed playback
and paused. Note this event will **not** fire for audio with
[Looped](AudioTextToSpeech.md) set to `true` since it continues
playing upon reaching its end. This event will also **not** fire when the
audio is paused before playback has completed; for this, use
[AudioTextToSpeech:GetPropertyChangedSignal()](AudioTextToSpeech.md) on the
[IsPlaying](AudioTextToSpeech.md) property.

This event may be used to destroy an [AudioTextToSpeech](AudioTextToSpeech.md) object when
it has completed playback.


**Security:** None

**Capabilities:** ["Audio"]

### AudioTextToSpeech.Looped

Fires when the [AudioTextToSpeech](AudioTextToSpeech.md) object loops.


Event that fires after the [AudioTextToSpeech](AudioTextToSpeech.md) object loops. This
happens when the audio reaches the end of its content and
[Looping](AudioTextToSpeech.md) is `true`.

This event does **not** fire if the audio is looped manually by changing
its [TimePosition](AudioTextToSpeech.md).


**Security:** None

**Capabilities:** ["Audio"]

### AudioTextToSpeech.WiringChanged

Fires when another instance is connected to or disconnected from the
[AudioTextToSpeech](AudioTextToSpeech.md) via a [Wire](Wire.md).


Event that fires after a [Wire](Wire.md) becomes connected or disconnected,
and that [Wire](Wire.md) is now or was previously connected to a pin on the
[AudioTextToSpeech](AudioTextToSpeech.md) and to some other wirable instance.


**Parameters**

- connected (`boolean`): Whether the instance got connected or disconnected.


- pin (`string`): The pin on the [AudioTextToSpeech](AudioTextToSpeech.md) that the [Wire](Wire.md)
targets.


- wire (`Wire`): The [Wire](Wire.md) between the [AudioTextToSpeech](AudioTextToSpeech.md) and the other
instance.


- instance (`Instance`): The other instance that is or was connected through the [Wire](Wire.md).


**Security:** None

**Capabilities:** ["Audio"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#audiotexttospeech) — 21 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
