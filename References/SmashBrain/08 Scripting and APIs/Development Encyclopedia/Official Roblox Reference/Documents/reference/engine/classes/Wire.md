---
title: Wire — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/Wire.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Wire.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# Wire

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/Wire.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Connects one or more [Instances](Instance.md) to form a processing graph of
their streams. At the moment, only audio streams are supported, but this may
expand in the future.


[Wire](Wire.md) connects one or more [Instances](Instance.md) to form a
processing graph of their streams. Each [Wire](Wire.md) connects a source and
target instance, and a source and target "pin" within each of those instances.
Pins are string identifiers that select which stream is to be carried by the
wire.

At the moment, only audio streams are supported, but this may expand in the
future.

The following instances may be connected by [Wires](Wire.md):

- [AudioAnalyzer](AudioAnalyzer.md)
- [AudioChannelMixer](AudioChannelMixer.md)
- [AudioChannelSplitter](AudioChannelSplitter.md)
- [AudioChorus](AudioChorus.md)
- [AudioCompressor](AudioCompressor.md)
- [AudioDeviceInput](AudioDeviceInput.md)
- [AudioDeviceOutput](AudioDeviceOutput.md)
- [AudioDistortion](AudioDistortion.md)
- [AudioEcho](AudioEcho.md)
- [AudioEmitter](AudioEmitter.md)
- [AudioEqualizer](AudioEqualizer.md)
- [AudioFader](AudioFader.md)
- [AudioFilter](AudioFilter.md)
- [AudioFlanger](AudioFlanger.md)
- [AudioGate](AudioGate.md)
- [AudioLimiter](AudioLimiter.md)
- [AudioListener](AudioListener.md)
- [AudioPitchShifter](AudioPitchShifter.md)
- [AudioPlayer](AudioPlayer.md)
- [AudioRecorder](AudioRecorder.md)
- [AudioReverb](AudioReverb.md)
- [AudioSpeechToText](AudioSpeechToText.md)
- [AudioTextToSpeech](AudioTextToSpeech.md)
- [AudioTremolo](AudioTremolo.md)
- [VideoPlayer](VideoPlayer.md)
- [VideoDisplay](VideoDisplay.md)


**Inherits:** [Instance](Instance.md)

**Memory Category:** Instances

## Properties

### Wire.Connected

Denotes whether the [Wire](Wire.md) is carrying a stream of data.


Denotes whether the [Wire](Wire.md) is connected, meaning its
[SourceInstance](Wire.md),
[TargetInstance](Wire.md),
[SourceName](Wire.md), and [TargetName](Wire.md)
properties are all assigned, the corresponding
[SourceName](Wire.md) and [TargetName](Wire.md)
pins exist on [SourceInstance](Wire.md) and
[TargetInstance](Wire.md) respectively, and the
connection does not result in a cyclic processing graph.


**Type:** boolean

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Connections

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Basic"]

### Wire.SourceInstance

The [Instance](Instance.md) producing a stream to be carried over the wire.


The [Instance](Instance.md) producing a stream to be carried over the wire. At
the moment, only audio streams are wirable.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Connections

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Wire.SourceName

The name of the pin on [SourceInstance](Wire.md) that is
producing a stream.


The name of the pin on [SourceInstance](Wire.md) that is
producing a stream. At the moment, various audio instances only have an
**Output** pin, but this may expand in the future. The default value of
this property is **Output** so it is not yet necessary to change.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Connections

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Wire.TargetInstance

The [Instance](Instance.md) to receive a stream from
[SourceInstance](Wire.md).


The [Instance](Instance.md) intended to receive a stream from
[SourceInstance](Wire.md). Currently, only audio streams
are wirable.


**Type:** Instance

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Connections

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

### Wire.TargetName

The name of the pin on [TargetInstance](Wire.md) that is
receiving a stream.


The name of the pin on [TargetInstance](Wire.md) that is
receiving a stream. At the moment, audio instances typically have an
**Input** pin, but [AudioCompressor](AudioCompressor.md) has an additional **Sidechain**
pin. This may expand in the future.


**Type:** string

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Connections

**Serialization:** {"can_load": true, "can_save": true}

**Capabilities:** ["Basic"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#wire) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
