---
title: 'MDN — AudioContext: createMediaStreamTrackSource() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamTrackSource
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f33650c895ea6a8e55096cb323f83619248c21df771df7c873f55f42ae402d0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — AudioContext: createMediaStreamTrackSource() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioContext: createMediaStreamSource() method](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md) · [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) · [MediaDevices: getUserMedia() method](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamTrackSource) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediastreamtracksource/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/createmediastreamtracksource/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioContext.createMediaStreamTrackSource`

## Reference text

The **`createMediaStreamTrackSource()`** method of the [AudioContext](Web-API-AudioContext--93abcf6983.md) interface creates and returns a [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) which represents an audio source whose data comes from the specified [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md).

This differs from [createMediaStreamSource()](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md), which creates a [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md) whose audio comes from the audio track in a specified [MediaStream](Web-API-MediaStream--61019d13ad.md) whose [id](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/id) is first, lexicographically (alphabetically).

## Syntax

```js-nolint
createMediaStreamTrackSource(track)
```

### Parameters

- `track`
  - : The [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) to use as the source of all audio data for the
    new node.

### Return value

A [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) object which acts as a source for
audio data found in the specified audio track.

## Examples

In this example, [getUserMedia()](Web-API-MediaDevices-getUserMedia--6061ff2ca4.md) is used to
request access to the user's microphone. Once that access is attained, an audio context
is established and a [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) is created using
`createMediaStreamTrackSource()`, taking its audio from the first audio track
in the stream returned by `getUserMedia()`.

Then a [BiquadFilterNode](Web-API-BiquadFilterNode--cd2bd686b3.md) is created using
[createBiquadFilter()](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/createBiquadFilter), and it's
configured as desired to perform a lowshelf filter on the audio coming from the source.
The output from the microphone is then routed into the new biquad filter, and the
filter's output is in turn routed to the audio context's
[destination](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/destination).

```js
navigator.mediaDevices
  .getUserMedia({ audio: true, video: false })
  .then((stream) => {
    audio.srcObject = stream;
    audio.onloadedmetadata = (e) => {
      audio.play();
      audio.muted = true;
    };

    const audioCtx = new AudioContext();
    const audioTracks = stream.getAudioTracks();
    const source = audioCtx.createMediaStreamTrackSource(audioTracks[0]);

    const biquadFilter = audioCtx.createBiquadFilter();
    biquadFilter.type = "lowshelf";
    biquadFilter.frequency.value = 3000;
    biquadFilter.gain.value = 20;

    source.connect(biquadFilter);
    biquadFilter.connect(audioCtx.destination);
  })
  .catch((err) => {
    // Handle getUserMedia() error
  });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamTrackSource)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/createMediaStreamTrackSource)

## See also

- Web Audio API
- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md)
