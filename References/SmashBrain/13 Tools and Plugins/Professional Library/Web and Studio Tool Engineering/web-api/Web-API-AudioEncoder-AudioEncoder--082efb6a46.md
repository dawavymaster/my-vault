---
title: 'MDN — AudioEncoder: AudioEncoder() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/AudioEncoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e02a194487e4c8284dae32c52c1ca0c5a5ce91636f5e6dc1a6d0f3d31b0e8041
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — AudioEncoder: AudioEncoder() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/AudioEncoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioencoder/audioencoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioencoder/audioencoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AudioEncoder.AudioEncoder`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`AudioEncoder()`** constructor creates a new [AudioEncoder](Web-API-AudioEncoder-AudioEncoder--082efb6a46.md) object with the provided `init.output` callback assigned as the output callback, the provided `init.error` callback as the error callback, and the [AudioEncoder.state](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/state) set to `"unconfigured"`.

## Syntax

```js-nolint
new AudioEncoder(init)
```

### Parameters

- `init`
  - : An object containing two required callbacks.
    - `output`
      - : A callback which takes an [EncodedAudioChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedAudioChunk) object as the first argument, and an optional metadata object as the second. The metadata object has one member, `decoderConfig` which has an object as its value containing:
        - `codec`
          - : A string containing a [valid codec string](https://w3c.github.io/webcodecs/codec_registry.html#audio-codec-registry).
        - `sampleRate`
          - : An integer representing the number of frame samples per second.
        - `numberOfChannels`
          - : An integer representing the number of audio channels.
        - `description` *[optional]*
          - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing a sequence of codec specific bytes, commonly known as extradata.
    - `error`
      - : A callback which takes an [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) object as its only argument.

## Examples

In the following example an `AudioEncoder` is created with the two required callback functions, one to deal with the decoded frame and the other to handle errors.

```js
const audioEncoder = new AudioEncoder({
  output: processAudio,
  error: onEncoderError,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/AudioEncoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/AudioEncoder)
