---
title: 'MDN — AudioBuffer: AudioBuffer() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/AudioBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 44f155112a31096b15d638b9a8a71202f6ce7bf5965f672d82b99ac043f229e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — AudioBuffer: AudioBuffer() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioBuffer](Web-API-AudioBuffer--820829ed03.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/AudioBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffer/audiobuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiobuffer/audiobuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AudioBuffer.AudioBuffer`

## Reference text

The **`AudioBuffer`** constructor of
the [Web Audio API](Web-API-Web_Audio_API--17f4cae730.md) creates a new
[AudioBuffer](Web-API-AudioBuffer--820829ed03.md) object.

## Syntax

```js-nolint
new AudioBuffer(options)
```

### Parameters

- `options`
  - : Options are as follows:
    - `length`
      - : The size of the audio buffer in sample-frames. To determine
        the `length` to use for a specific number of seconds of audio, use
        `numSeconds * sampleRate`.
    - `numberOfChannels`
      - : The number of channels for the buffer. The
        default is 1, and all user agents are required to support at least 32 channels.
    - `sampleRate`
      - : The sample rate in Hz for the buffer. The default is
        the sample rate of the `context` used in constructing this object. User
        agents are required to support sample rates from 8,000 Hz to 96,000 Hz (but are
        allowed to go farther outside this range).

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if one or more of the options are negative or otherwise has an invalid value
    (such as `numberOfChannels` being higher than supported,
    or a `sampleRate` outside the nominal range).
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if there isn't enough memory available to allocate the buffer.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/AudioBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioBuffer/AudioBuffer)
