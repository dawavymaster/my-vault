---
title: MDN — MediaStreamTrackAudioSourceNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 876a61ea95adffff0ea89d3b8b75a50dcecbdf47fc34df7c53b09d3fa4f1a5b7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — MediaStreamTrackAudioSourceNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext: createMediaStreamSource() method](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md) · [AudioContext: createMediaStreamTrackSource() method](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrackAudioSourceNode: MediaStreamTrackAudioSourceNode() constructor](Web-API-MediaStreamTrackAudioSourceNode-MediaStreamTrackAudioSour--8081b0c069.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrackaudiosourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrackaudiosourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaStreamTrackAudioSourceNode`

## Reference text

The **`MediaStreamTrackAudioSourceNode`** interface is a type of [AudioNode](Web-API-AudioNode--a6e726fdda.md) which represents a source of audio data taken from a specific [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) obtained through the [WebRTC](Web-API-WebRTC_API--69874c4967.md) or [Media Capture and Streams](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md) APIs.

The audio itself might be input from a microphone or other audio sampling device, or might be received through a [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), among other possible options.

A `MediaStreamTrackAudioSourceNode` has no inputs and exactly one output, and is created using the [AudioContext.createMediaStreamTrackSource()](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md) method. This interface is similar to [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md), except it lets you specifically state the track to use, rather than assuming the first audio track on a stream.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td>
        defined by the first audio [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
        passed to the
        [AudioContext.createMediaStreamTrackSource()](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md)
        method that created it.
      </td>
    </tr>
  </tbody>
</table>

## Constructor

- [MediaStreamTrackAudioSourceNode()](Web-API-MediaStreamTrackAudioSourceNode-MediaStreamTrackAudioSour--8081b0c069.md)
  - : Creates a new `MediaStreamTrackAudioSourceNode` object instance with the specified options.

## Instance properties

_The `MediaStreamTrackAudioSourceNode` interface has no properties of its own; however, it inherits the properties of its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)._

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`AudioContext.createMediaStreamSource()`](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md) for example code that uses this object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Media Capture and Streams API (Media Streams)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md)
