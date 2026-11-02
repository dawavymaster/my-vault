---
title: 'MDN — MediaStreamTrackAudioSourceNode: MediaStreamTrackAudioSourceNode() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode/MediaStreamTrackAudioSourceNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aa5f081f8eb317fabb1bb4a5b6e14b5a699d5a0e80ac5a2fc797978d289e2745
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — MediaStreamTrackAudioSourceNode: MediaStreamTrackAudioSourceNode() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioContext: createMediaStreamTrackSource() method](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode/MediaStreamTrackAudioSourceNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrackaudiosourcenode/mediastreamtrackaudiosourcenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrackaudiosourcenode/mediastreamtrackaudiosourcenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.MediaStreamTrackAudioSourceNode.MediaStreamTrackAudioSourceNode`

## Reference text

The [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)'s **`MediaStreamTrackAudioSourceNode()`** constructor creates and returns a new [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) object whose audio is taken from the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) specified in the given options object.

Another way to create a `MediaStreamTrackAudioSourceNode` is to call the [AudioContext.createMediaStreamTrackSource()](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md) method, specifying the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) from which you want to obtain audio.

## Syntax

```js-nolint
new MediaStreamTrackAudioSourceNode(context, options)
```

### Parameters

- `context`
  - : An [AudioContext](Web-API-AudioContext--93abcf6983.md) representing the audio context you want the node to be associated with.
- `options`
  - : An object defining the properties you want the `MediaStreamTrackAudioSourceNode` to have:
    - `mediaStreamTrack`
      - : The [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) from which to take audio data for this node's output.

### Return value

A new [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) object representing the audio node whose media is obtained from the specified media track.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified `context` is not an [AudioContext](Web-API-AudioContext--93abcf6983.md).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) isn't an audio track (that is, its [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) property isn't `audio`).

## Example

This example uses [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) to obtain access to the user's camera, then creates a new [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md) from the first audio track provided by the device.

```js
const audioCtx = new AudioContext();

if (navigator.mediaDevices.getUserMedia) {
  navigator.mediaDevices
    .getUserMedia({
      audio: true,
      video: false,
    })
    .then((stream) => {
      const options = {
        mediaStreamTrack: stream.getAudioTracks()[0],
      };

      const source = new MediaStreamTrackAudioSourceNode(audioCtx, options);
      source.connect(audioCtx.destination);
    })
    .catch((err) => {
      console.error(`The following gUM error occurred: ${err}`);
    });
} else {
  console.log("new getUserMedia not supported on your browser!");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode/MediaStreamTrackAudioSourceNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackAudioSourceNode/MediaStreamTrackAudioSourceNode)
