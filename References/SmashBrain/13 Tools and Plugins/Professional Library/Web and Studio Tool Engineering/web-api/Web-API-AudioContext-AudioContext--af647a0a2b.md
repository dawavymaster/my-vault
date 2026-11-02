---
title: 'MDN — AudioContext: AudioContext() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/AudioContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d0f568348152d36a9fe017c13e8092e572396ae3e8f43e861fba0efcc003ba59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 586
---

# MDN — AudioContext: AudioContext() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioContext](Web-API-AudioContext--93abcf6983.md) · [AudioNode](Web-API-AudioNode--a6e726fdda.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) · [MediaDevices: enumerateDevices() method](Web-API-MediaDevices-enumerateDevices--3151361caa.md) · [OfflineAudioContext: OfflineAudioContext() constructor](Web-API-OfflineAudioContext-OfflineAudioContext--ce85bf2e8c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/AudioContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/audiocontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiocontext/audiocontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AudioContext.AudioContext`

## Reference text

The **`AudioContext()`** constructor
creates a new [AudioContext](Web-API-AudioContext--93abcf6983.md) object which represents an audio-processing
graph, built from audio modules linked together, each represented by an
[AudioNode](Web-API-AudioNode--a6e726fdda.md).

## Syntax

```js-nolint
new AudioContext()
new AudioContext(options)
```

### Parameters

- `options` *[optional]*
  - : An object used to configure the context. The available properties are:
    - `latencyHint` *[optional]*
      - : The type of playback that the context will be used for, as a predefined string (`"balanced"`, `"interactive"` or `"playback"`)
        or a double-precision floating-point value indicating the preferred maximum latency of the context in seconds.
        The user agent may or may not choose to meet this request;
        check the value of [AudioContext.baseLatency](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/baseLatency) to determine the true latency after creating the context.
        - `"balanced"`: The browser balances audio output latency and power consumption when selecting a latency value.
        - `"interactive"` (default value): The audio is involved in interactive elements,
          such as responding to user actions or needing to coincide with visual cues such as a video or game action.
          The browser selects the lowest possible latency that doesn't cause glitches in the audio. This is likely to require increased power consumption.
        - `"playback"`: The browser selects a latency that will maximize playback time by minimizing power consumption at the expense of latency.
          Useful for non-interactive playback, such as playing music.
    - `sampleRate` *[optional]*
      - : Indicates the sample rate to use for the new context. The value must be a floating-point value indicating the sample rate,
        in samples per second, for which to configure the new context;
        additionally, the value must be one which is supported by [AudioBuffer.sampleRate](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/sampleRate).
        The value will typically be between 8,000 Hz and 96,000 Hz; the default will vary depending on the output device, but the sample rate 44,100 Hz is the most common.
        If the `sampleRate` property is not included in the options, or the options are not specified when creating the audio context,
        the new context's output device's preferred sample rate is used by default.
    - `sinkId` *[optional]* *[experimental]*
      - : Specifies the sink ID of the audio output device to use for the `AudioContext`. This can take one of the following value types:
        - A string representing the sink ID, retrieved for example via the `deviceId` property of the [MediaDeviceInfo](Web-API-MediaDeviceInfo--8f9a9b0392.md) objects returned by [MediaDevices.enumerateDevices()](Web-API-MediaDevices-enumerateDevices--3151361caa.md).
        - An object representing different options for a sink ID. Currently, this takes a single property, `type`, with a value of `none`. Setting this parameter causes the audio to be processed without being played through any audio output device.

### Return value

A new [AudioContext](Web-API-AudioContext--93abcf6983.md) instance.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified `sampleRate` isn't supported by the context.

## Usage notes

The specification doesn't go into a lot of detail about things like how many audio
contexts a user agent should support, or minimum or maximum latency requirements (if
any), so these details can vary from browser to browser. Be sure to check the values if
they matter to you.

In particular, the specification doesn't indicate a maximum or minimum number of audio
contexts that must be able to be open at the same time, so this is left up to the
browser implementations to decide.

### Google Chrome

#### Per-tab audio context limitation in Chrome

Prior to version 66 Google Chrome only supported up to six audio contexts _per
tab_ at a time.

#### Non-standard exceptions in Chrome

If the value of the `latencyHint` property isn't valid,
Chrome throws a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception with the message
"The provided value '...' is not a valid enum value of type
AudioContextLatencyCategory".

## Example

This example creates a new [AudioContext](Web-API-AudioContext--93abcf6983.md) for interactive audio
(optimizing for latency), with a sample rate of 44.1kHz and a specific audio output.

```js
const audioCtx = new AudioContext({
  latencyHint: "interactive",
  sampleRate: 44100,
  sinkId: "bb04fea9a8318c96de0bd...", // truncated for brevity
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/AudioContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/AudioContext)

## See also

- [OfflineAudioContext()](Web-API-OfflineAudioContext-OfflineAudioContext--ce85bf2e8c.md) constructor
