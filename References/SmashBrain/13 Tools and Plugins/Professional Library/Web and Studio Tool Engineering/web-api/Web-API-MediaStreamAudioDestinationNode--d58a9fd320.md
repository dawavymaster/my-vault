---
title: MDN — MediaStreamAudioDestinationNode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioDestinationNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecc240bb21608c22589789dea8140b8534a0a54f8508de436010b8099cb8beba
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 240
---

# MDN — MediaStreamAudioDestinationNode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext: createMediaStreamDestination() method](Web-API-AudioContext-createMediaStreamDestination--7ef820e39c.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamAudioDestinationNode: MediaStreamAudioDestinationNode() constructor](Web-API-MediaStreamAudioDestinationNode-MediaStreamAudioDestinati--e0a031ae0a.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioDestinationNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamaudiodestinationnode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamaudiodestinationnode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaStreamAudioDestinationNode`

## Reference text

The `MediaStreamAudioDestinationNode` interface represents an audio destination consisting of a [WebRTC](Web-API-WebRTC_API--69874c4967.md) [MediaStream](Web-API-MediaStream--61019d13ad.md) with a single `AudioMediaStreamTrack`, which can be used in a similar way to a `MediaStream` obtained from [navigator.mediaDevices.getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md).

It is an [AudioNode](Web-API-AudioNode--a6e726fdda.md) that acts as an audio destination, created using the [AudioContext.createMediaStreamDestination()](Web-API-AudioContext-createMediaStreamDestination--7ef820e39c.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioDestinationNode)

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Number of inputs</th>
      <td><code>1</code></td>
    </tr>
    <tr>
      <th scope="row">Number of outputs</th>
      <td><code>0</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count</th>
      <td><code>2</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count mode</th>
      <td><code>"explicit"</code></td>
    </tr>
    <tr>
      <th scope="row">Channel count interpretation</th>
      <td><code>"speakers"</code></td>
    </tr>
  </tbody>
</table>

## Constructor

- [MediaStreamAudioDestinationNode()](Web-API-MediaStreamAudioDestinationNode-MediaStreamAudioDestinati--e0a031ae0a.md)
  - : Creates a new `MediaStreamAudioDestinationNode` object instance.

## Instance properties

_Inherits properties from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

- [MediaStreamAudioDestinationNode.stream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioDestinationNode/stream) *[read-only]*
  - : A [MediaStream](Web-API-MediaStream--61019d13ad.md) containing a single [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) whose [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is `audio` and with the same number of channels as the node. You can use this property to get a stream out of the audio graph and feed it into another construct, such as a [Media Recorder](Web-API-MediaStream_Recording_API--de99f33d53.md).

## Instance methods

_Inherits methods from its parent, [AudioNode](Web-API-AudioNode--a6e726fdda.md)_.

## Example

See [`AudioContext.createMediaStreamDestination()`](Web-API-AudioContext-createMediaStreamDestination--7ef820e39c.md) for example code that creates a `MediaStreamAudioDestinationNode` and uses it as a source for audio to be recorded.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioDestinationNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamAudioDestinationNode)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
