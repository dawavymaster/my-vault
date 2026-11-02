---
title: 'MDN — VideoDecoder: configure() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder/configure
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ba9a2ad00d65a10169ed05617e5301bd58a2eee662332ce2fcc7b675cf26d91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 367
---

# MDN — VideoDecoder: configure() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Gamut](../glossary/Glossary-Gamut--ad37250551.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder/configure) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videodecoder/configure/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videodecoder/configure/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.VideoDecoder.configure`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`configure()`** method of the [VideoDecoder](https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder) interface enqueues a control message to configure the video decoder for decoding chunks.

## Syntax

```js-nolint
configure(config)
```

### Parameters

- `config`
  - : An object containing the following members:
    - `codec`
      - : A string containing a [valid codec string](https://w3c.github.io/webcodecs/codec_registry.html#video-codec-registry). See ["codecs" parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) for details on codec string construction.
    - `description` *[optional]*
      - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing a sequence of codec specific bytes, commonly known as extradata.
    - `codedWidth` *[optional]*
      - : An integer representing the width of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) in pixels, including any non-visible padding, before any ratio adjustments.
    - `codedHeight` *[optional]*
      - : An integer representing the height of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) in pixels, including any non-visible padding, before any ratio adjustments.
    - `displayAspectWidth` *[optional]*
      - : An integer representing the horizontal dimension of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) in pixels when displayed.
    - `displayAspectHeight` *[optional]*
      - : An integer representing the vertical dimension of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) in pixels when displayed.
    - `colorSpace` *[optional]*
      - : An object representing a [VideoColorSpace](https://developer.mozilla.org/en-US/docs/Web/API/VideoColorSpace), containing the following members:
        - `primaries`
          - : A string representing the color [gamut](../glossary/Glossary-Gamut--ad37250551.md) of the video sample. One of:
            - `"bt709"`
            - `"bt470bg"`
            - `"smpte170m"`
        - `transfer`
          - : A string representing transfer characteristics. One of:
            - `"bt709"`
            - `"smpte170m"`
            - `"iec61966-2-1"`
        - `matrix`
          - : A string representing a matrix coefficient. One of:
            - `"rgb"`
            - `"bt709"`
            - `"bt470bg"`
            - `"smpte170m"`
    - `hardwareAcceleration` *[optional]*
      - : A hint as to the hardware acceleration method to use. One of:
        - `"no-preference"`
        - `"prefer-hardware"`
        - `"prefer-software"`
    - `optimizeForLatency` *[optional]*
      - : A boolean. If `true` this is a hint that the selected decoder should be optimized to minimize the number of [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk) objects that have to be decoded before a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) is output.
    - `flip` *[optional]*
      - : A boolean. If `true`, horizontal mirroring is applied. Defaults to `false`.
    - `rotation` *[optional]*
      - : An integer representing the rotation (0, 90, 180, or 270) in degrees clockwise. Defaults to `0`. Arbitrary numbers (including negatives) are rounded to the next quarter turn.

> [!NOTE]
> The registrations in the [WebCodecs Codec Registry](https://w3c.github.io/webcodecs/codec_registry.html#video-codec-registry) link to a specification detailing whether and how to populate the optional `description` member.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the provided `config` is invalid.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [state](https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder/state) is `"closed"`.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `config` is valid but the user agent cannot provide a codec that can decode this profile.

## Examples

The following example creates a new [VideoDecoder](https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder) and configures it with the `"vp8"` codec, a `codedWidth` of 640 pixels and a `codedHeight` of 480 pixels.

```js
const init = {
  output: handleFrame,
  error(e) {
    console.log(e.message);
  },
};

const config = {
  codec: "vp8",
  codedWidth: 640,
  codedHeight: 480,
};

let decoder = new VideoDecoder(init);
decoder.configure(config);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder/configure)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder/configure)

## See also

- [VideoDecoder.isConfigSupported()](https://developer.mozilla.org/en-US/docs/Web/API/VideoDecoder/isConfigSupported)
- [Codec String Support Table](https://webcodecsfundamentals.org/datasets/codec-support-table/)
