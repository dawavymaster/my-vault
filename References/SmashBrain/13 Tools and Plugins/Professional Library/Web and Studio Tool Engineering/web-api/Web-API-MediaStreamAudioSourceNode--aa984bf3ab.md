---
title: MDN — MediaStreamAudioSourceNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 203e991254c2122c210649a039e4001743c77db78e188e7ff6fc73bbfe08b436
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 424
---

# MDN — MediaStreamAudioSourceNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext: createMediaStreamSource() method](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamaudiosourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamaudiosourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaStreamAudioSourceNode`

## Reference text

The **`MediaStreamAudioSourceNode`** interface is a type of [AudioNode](Web-API-AudioNode--a6e726fdda.md) which operates as an audio source whose media is received from a [MediaStream](Web-API-MediaStream--61019d13ad.md) obtained using the WebRTC or Media Capture and Streams APIs.

This media could be from a microphone (through [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md)) or from a remote peer on a WebRTC call (using the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s audio tracks).

A `MediaStreamAudioSourceNode` has no inputs and exactly one output, and is created using the [AudioContext.createMediaStreamSource()](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md) method.

The `MediaStreamAudioSourceNode` takes the audio from the _first_ [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) whose [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) attribute's value is `audio`. See [Track ordering](#track_ordering) for more information about the order of tracks.

The number of channels output by the node matches the number of tracks found in the selected audio track.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioSourceNode)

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
        2 (but note that [AudioNode.channelCount](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelCount) is only used for up-mixing and down-mixing [AudioNode](Web-API-AudioNode--a6e726fdda.md) inputs, and <code>MediaStreamAudioSourceNode</code> doesn't have any input)
      </td>
    </tr>
  </tbody>
</table>

## Constructor

- [MediaStreamAudioSourceNode()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioSourceNode/MediaStreamAudioSourceNode)
  - : Creates a new `MediaStreamAudioSourceNode` object instance with the specified options.

## Instance properties

_In addition to the following properties, `MediaStreamAudioSourceNode` inherits the properties of its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)._

- [mediaStream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioSourceNode/mediaStream) *[read-only]*
  - : The [MediaStream](Web-API-MediaStream--61019d13ad.md) used when constructing this `MediaStreamAudioSourceNode`.

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Usage notes

### Track ordering

For the purposes of the `MediaStreamTrackAudioSourceNode` interface, the order of the audio tracks on the stream is determined by taking the tracks whose [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is `audio`, then sorting the tracks by their [id](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/id) property's values, in Unicode code point order (essentially, in alphabetical or lexicographical order, for IDs which are simple alphanumeric strings).

The **first** track, then, is the track whose `id` comes first when the tracks' IDs are all sorted by Unicode code point.

However, it's important to note that the rule establishing this ordering was added long after this interface was first introduced into the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md). As such, you can't easily rely on the order matching between any two browsers or browser versions.

The [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) interface is similar to `MediaStreamAudioSourceNode`, but avoids this problem by letting you specify which track you want to use.

## Example

See [`AudioContext.createMediaStreamSource()`](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md) for example code that uses this object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioSourceNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Media Capture and Streams API (Media Streams)](Web-API-Media_Capture_and_Streams_API--10b7810a4d.md)
- [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md)
