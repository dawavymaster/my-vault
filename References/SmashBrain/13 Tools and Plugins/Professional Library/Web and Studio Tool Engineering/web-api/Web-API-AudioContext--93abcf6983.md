---
title: MDN — AudioContext
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 25ca021c8fad04dd9bc245cc8f2bd65b685020329a80d178af5f2f8ddfcef178
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 352
---

# MDN — AudioContext

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext: AudioContext() constructor](Web-API-AudioContext-AudioContext--af647a0a2b.md) · [AudioContext: close() method](Web-API-AudioContext-close--2b2cafe6b1.md) · [AudioContext: createMediaElementSource() method](Web-API-AudioContext-createMediaElementSource--8702c7f6ba.md) · [AudioContext: createMediaStreamDestination() method](Web-API-AudioContext-createMediaStreamDestination--7ef820e39c.md) · [AudioContext: createMediaStreamSource() method](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md) · [AudioContext: createMediaStreamTrackSource() method](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AudioContext`

## Reference text

The `AudioContext` interface represents an audio-processing graph built from audio modules linked together, each represented by an [AudioNode](Web-API-AudioNode--a6e726fdda.md).

An audio context controls both the creation of the nodes it contains and the execution of the audio processing, or decoding. You need to create an `AudioContext` before you do anything else, as everything happens inside a context. It's recommended to create one AudioContext and reuse it instead of initializing a new one each time, and it's OK to use a single `AudioContext` for several different audio sources and pipeline concurrently.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext)

## Constructor

- [AudioContext()](Web-API-AudioContext-AudioContext--af647a0a2b.md)
  - : Creates and returns a new `AudioContext` object.

## Instance properties

_Also inherits properties from its parent interface, [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)._

- [AudioContext.baseLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/baseLatency) *[read-only]*
  - : Returns the number of seconds of processing latency incurred by the `AudioContext` passing the audio from the [AudioDestinationNode](Web-API-AudioDestinationNode--63d0352a1f.md) to the audio subsystem.
- [AudioContext.outputLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/outputLatency) *[read-only]*
  - : Returns an estimation of the output latency of the current audio context.
- [AudioContext.playbackStats](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/playbackStats) *[read-only]* *[experimental]*
  - : Returns an [AudioPlaybackStats](Web-API-AudioPlaybackStats--f4140427d6.md) object providing access to duration, underrun, and latency statistics for the `AudioContext`.
- [AudioContext.sinkId](Web-API-AudioContext-sinkId--7a6b1d5edf.md) *[read-only]* *[experimental]* *[secure context required]*
  - : Returns the sink ID of the current output audio device.

## Instance methods

_Also inherits methods from its parent interface, [BaseAudioContext](Web-API-BaseAudioContext--ec58f1fbad.md)._

- [AudioContext.close()](Web-API-AudioContext-close--2b2cafe6b1.md)
  - : Closes the audio context, releasing any system audio resources that it uses.
- [AudioContext.createMediaElementSource()](Web-API-AudioContext-createMediaElementSource--8702c7f6ba.md)
  - : Creates a [MediaElementAudioSourceNode](Web-API-MediaElementAudioSourceNode--45b238811a.md) associated with an [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md). This can be used to play and manipulate audio from [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) or [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements.
- [AudioContext.createMediaStreamSource()](Web-API-AudioContext-createMediaStreamSource--8e37f0b8f0.md)
  - : Creates a [MediaStreamAudioSourceNode](Web-API-MediaStreamAudioSourceNode--aa984bf3ab.md) associated with a [MediaStream](Web-API-MediaStream--61019d13ad.md) representing an audio stream which may come from the local computer microphone or other sources.
- [AudioContext.createMediaStreamDestination()](Web-API-AudioContext-createMediaStreamDestination--7ef820e39c.md)
  - : Creates a [MediaStreamAudioDestinationNode](Web-API-MediaStreamAudioDestinationNode--d58a9fd320.md) associated with a [MediaStream](Web-API-MediaStream--61019d13ad.md) representing an audio stream which may be stored in a local file or sent to another computer.
- [AudioContext.createMediaStreamTrackSource()](Web-API-AudioContext-createMediaStreamTrackSource--6bc06b43f2.md)
  - : Creates a [MediaStreamTrackAudioSourceNode](Web-API-MediaStreamTrackAudioSourceNode--91afe4afc5.md) associated with a [MediaStream](Web-API-MediaStream--61019d13ad.md) representing a media stream track.
- [AudioContext.getOutputTimestamp()](Web-API-AudioContext-getOutputTimestamp--99fa80b6f1.md)
  - : Returns a new `AudioTimestamp` object containing two audio timestamp values relating to the current audio context.
- [AudioContext.resume()](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/resume)
  - : Resumes the progression of time in an audio context that has previously been suspended/paused.
- [AudioContext.setSinkId()](Web-API-AudioContext-setSinkId--216b2f659c.md) *[experimental]* *[secure context required]*
  - : Sets the output audio device for the `AudioContext`.
- [AudioContext.suspend()](Web-API-AudioContext-suspend--42f2c84772.md)
  - : Suspends the progression of time in the audio context, temporarily halting audio hardware access and reducing CPU/battery usage in the process.

## Events

- [sinkchange](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/sinkchange_event) *[experimental]*
  - : Fired when the output audio device (and therefore, the [AudioContext.sinkId](Web-API-AudioContext-sinkId--7a6b1d5edf.md)) has changed.

## Examples

Basic audio context declaration:

```js
const audioCtx = new AudioContext();

const oscillatorNode = audioCtx.createOscillator();
const gainNode = audioCtx.createGain();
const finish = audioCtx.destination;
// etc.
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext)

## See also

- [Using the Web Audio API](Web-API-Web_Audio_API-Using_Web_Audio_API--c0709c76b5.md)
- [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md)
