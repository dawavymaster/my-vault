---
title: 'MDN — VideoEncoder: VideoEncoder() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/VideoEncoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae7d1c37571655da3454a0a9b1a9bf9b26faee0e77793aced2bf807d8627d346
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — VideoEncoder: VideoEncoder() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/VideoEncoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoencoder/videoencoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoencoder/videoencoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.VideoEncoder.VideoEncoder`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`VideoEncoder()`** constructor creates a new [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) object with the provided `options.output` callback assigned as the output callback, the provided `options.error` callback as the error callback, and sets the [VideoEncoder.state](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/state) to `"unconfigured"`.

## Syntax

```js-nolint
new VideoEncoder(options)
```

### Parameters

- `options`
  - : An object containing two required callbacks.
    - `output`
      - : A callback which takes an [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk) object as the first argument, and an optional metadata object as the second. The metadata object has three members:
        - `decoderConfig` *[optional]*
          - : An object containing:
            - `codec`
              - : A string containing a [valid codec string](https://w3c.github.io/webcodecs/codec_registry.html#video-codec-registry).
            - `description` *[optional]*
              - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing a sequence of codec-specific bytes, commonly known as "extradata".
            - `codedWidth` *[optional]*
              - : An integer representing the width of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) in pixels, potentially including non-visible padding, and prior to considering potential ratio adjustments.
            - `codedHeight` *[optional]*
              - : An integer representing the height of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) in pixels, potentially including non-visible padding, and prior to considering potential ratio adjustments.
            - `displayAspectWidth` *[optional]*
              - : An integer representing the horizontal dimension of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)'s [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio) when displayed.
            - `displayAspectHeight` *[optional]*
              - : An integer representing the vertical dimension of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)'s aspect ratio when displayed.
            - `colorSpace` *[optional]*
              - : An object you pass to the [VideoColorSpace](https://developer.mozilla.org/en-US/docs/Web/API/VideoColorSpace) constructor as the `init` argument, configuring the [VideoFrame.colorSpace](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/colorSpace) for [VideoFrames](Web-API-VideoFrame--d42de6f1b7.md) associated with this `decoderConfig` object. If `colorSpace` exists, the provided values will override any in-band values from the bitstream.
            - `hardwareAcceleration` *[optional]*
              - : A string that configures hardware acceleration for this codec. Defaults to `"no-preference"`. Options are:
                - `"no-preference"`
                - `"prefer-hardware"`
                - `"prefer-software"`
            - `optimizeForLatency` *[optional]*
              - : A boolean representing whether the selected decoder should be configured to minimize the number of [EncodedVideoChunks](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk) that have to be decoded before a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) is output.
        - `svc` *[optional]*
          - : An optional object with only one member: `temporalLayerId`, which is a number that identifies the [temporal layer](https://w3c.github.io/webcodecs/#temporal-layer) for the associated [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk).
        - `alphaSideData` *[optional]*
          - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md)
            that contains the [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk)'s extra alpha channel data.
    - `error`
      - : A callback which takes an [Error](../web-javascript/Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) object as its only argument.

## Examples

In the following example a `VideoEncoder` is created with the two required callback functions, one to deal with the encoded frame and the other to handle errors.

```js
const videoEncoder = new VideoEncoder({
  output(chunk, metadata) {
    console.log(chunk.timestamp);
    console.log(chunk.byteLength);
    console.log(JSON.stringify(metadata));
  },
  error(error) {
    console.log(error);
  },
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/VideoEncoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/VideoEncoder)
