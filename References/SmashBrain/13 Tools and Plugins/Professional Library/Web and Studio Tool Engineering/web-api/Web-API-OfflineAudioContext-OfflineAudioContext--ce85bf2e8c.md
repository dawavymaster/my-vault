---
title: 'MDN — OfflineAudioContext: OfflineAudioContext() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/OfflineAudioContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a49e2fcc076a76799827adc4bdd30fc42ab98c776d37214ea3470bed9216f48
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 333
---

# MDN — OfflineAudioContext: OfflineAudioContext() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioContext: AudioContext() constructor](Web-API-AudioContext-AudioContext--af647a0a2b.md) · [BaseAudioContext: createBuffer() method](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/OfflineAudioContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offlineaudiocontext/offlineaudiocontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offlineaudiocontext/offlineaudiocontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.OfflineAudioContext.OfflineAudioContext`

## Reference text

The
**`OfflineAudioContext()`** constructor—part of the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md)—creates and returns a new
[OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) object instance, which can then be used to render
audio to an [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) rather than to an audio output device.

## Syntax

```js-nolint
new OfflineAudioContext(options)

new OfflineAudioContext(numberOfChannels, length, sampleRate)
```

### Parameters

You can specify the parameters for the `OfflineAudioContext()` constructor
as either the same set of parameters as are inputs into the
[BaseAudioContext.createBuffer](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md) method, or by passing those parameters in an
`options` object. Either way, the individual parameters are the same.

- `numberOfChannels`
  - : An integer specifying the number of channels the resulting
    [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) should have.
- `length`
  - : An integer specifying the size of the buffer to create for the audio context, in
    sample-frames, where one sample-frame is a unit that can contain a single sample of
    audio data for every channel in the audio data. For example, a 5-second buffer with a
    `sampleRate` of 48000Hz would have a length of
    `5 * 48000 = 240000` sample-frames.
- `sampleRate`
  - : The sample-rate of the linear audio data in sample-frames per second. All user
    agents are required to support a range of 8000Hz to 96000Hz, and may support a wider
    range than that. The most commonly-used rate is 44100Hz, which is the sample rate used
    by CD audio.

It is important to note that, whereas you can create a new [AudioContext](Web-API-AudioContext--93abcf6983.md)
using the [AudioContext()](Web-API-AudioContext-AudioContext--af647a0a2b.md) constructor
with no arguments, the `OfflineAudioContext()` constructor requires three
arguments, since it needs to create an `AudioBuffer`. This works in exactly
the same way as when you create a new [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) with the
[BaseAudioContext.createBuffer](Web-API-BaseAudioContext-createBuffer--4c5f9acb24.md) method. For more detail, read [Audio buffers: frames, samples and channels](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) from our [Basic concepts](Web-API-Web_Audio_API-Basic_concepts_behind_Web_Audio_API--0ebd304470.md) guide.

### Return value

A new [OfflineAudioContext](Web-API-OfflineAudioContext--b8fbe2c823.md) object whose associated
`AudioBuffer` is configured as requested.

Like a regular `AudioContext`, an
`OfflineAudioContext` can be the target of events, therefore it implements
the [EventTarget](Web-API-EventTarget--2559768534.md) interface.

## Examples

```js
const offlineCtx = new OfflineAudioContext({
  numberOfChannels: 2,
  length: 44100 * 40,
  sampleRate: 44100,
});
const source = offlineCtx.createBufferSource();
// …
```

For a full working example, see our [offline-audio-context-promise](https://mdn.github.io/webaudio-examples/offline-audio-context-promise/)
GitHub repo (see the [source code](https://github.com/mdn/webaudio-examples/blob/main/offline-audio-context-promise/index.html) too.)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/OfflineAudioContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/OfflineAudioContext)
