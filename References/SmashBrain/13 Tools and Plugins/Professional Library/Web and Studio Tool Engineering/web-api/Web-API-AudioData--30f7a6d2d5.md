---
title: MDN — AudioData
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 995d42d3c7df67bf24d4ac2d7fa16f4b0cb365dbb69eca7d25542e26f98e71ee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 357
---

# MDN — AudioData

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioData: copyTo() method](Web-API-AudioData-copyTo--4ceb22426a.md) · [Insertable Streams for MediaStreamTrack API](Web-API-Insertable_Streams_for_MediaStreamTrack_API--6d5b6f921d.md) · [MediaStreamTrackProcessor](Web-API-MediaStreamTrackProcessor--e7da6f5fd0.md) · [WebCodecs API](Web-API-WebCodecs_API--48ebf29e08.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Digital audio concepts](../web-media/Web-Media-Guides-Formats-Audio_concepts--aedcf89210.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiodata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiodata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioData`

## Reference text

*[worker availability: see upstream page]*

The **`AudioData`** interface of the [WebCodecs API](Web-API-WebCodecs_API--48ebf29e08.md) represents an audio sample.

`AudioData` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Description

An audio track consists of a stream of audio samples, each sample representing a captured moment of sound. An `AudioData` object is a representation of such a sample. Working alongside the interfaces of the [Insertable Streams API](Web-API-Insertable_Streams_for_MediaStreamTrack_API--6d5b6f921d.md), you can break a stream into individual `AudioData` objects with [MediaStreamTrackProcessor](Web-API-MediaStreamTrackProcessor--e7da6f5fd0.md), or construct an audio track from a stream of frames with [MediaStreamTrackGenerator](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackGenerator).

> [!NOTE]
> Find out more about audio on the web in [Digital audio concepts](../web-media/Web-Media-Guides-Formats-Audio_concepts--aedcf89210.md).

### The media resource

An `AudioData` object contains a reference to an attached **media resource**. This media resource contains the actual audio sample data described by the object. A media resource is maintained by the user agent until it is no longer referenced by an `AudioData` object, for example when [AudioData.close()](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/close) is called.

### Planes and audio format

To return the sample format of an `AudioData` use the [AudioData.format](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/format) property. The format may be described as **interleaved** or **planar**. In interleaved formats, the audio samples from the different channels are laid out in a single buffer, described as a **plane**. This plane contains a number of elements equal to [AudioData.numberOfFrames](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/numberOfFrames) \* [AudioData.numberOfChannels](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/numberOfChannels).

In planar format, the number of planes is equal to [AudioData.numberOfChannels](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/numberOfChannels), and each plane is a buffer containing a number of elements equal to [AudioData.numberOfFrames](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/numberOfFrames).

## Constructor

- [AudioData()](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/AudioData)
  - : Creates a new `AudioData` object.

## Instance properties

- [AudioData.format](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/format) *[read-only]*
  - : Returns the sample format of the audio.
- [AudioData.sampleRate](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/sampleRate) *[read-only]*
  - : Returns the sample rate of the audio in Hz.
- [AudioData.numberOfFrames](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/numberOfFrames) *[read-only]*
  - : Returns the number of frames.
- [AudioData.numberOfChannels](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/numberOfChannels) *[read-only]*
  - : Returns the number of audio channels.
- [AudioData.duration](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/duration) *[read-only]*
  - : Returns the duration of the audio in microseconds.
- [AudioData.timestamp](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/timestamp) *[read-only]*
  - : Returns the timestamp of the audio in microseconds.

## Instance methods

- [AudioData.allocationSize()](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/allocationSize)
  - : Returns the number of bytes required to hold the sample as filtered by options passed into the method.
- [AudioData.copyTo()](Web-API-AudioData-copyTo--4ceb22426a.md)
  - : Copies the samples from the specified plane of the `AudioData` object to the destination.
- [AudioData.clone()](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/clone)
  - : Creates a new `AudioData` object with reference to the same media resource as the original.
- [AudioData.close()](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/close)
  - : Clears all states and releases the reference to the media resource.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioData)
