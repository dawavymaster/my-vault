---
title: 'MDN — VideoEncoder: encode() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/encode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2fc8fb322a32033dbedf264dac8a84fb62b3f3642fb57eecd6fe8b42e4074079
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
---

# MDN — VideoEncoder: encode() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [VideoEncoder: VideoEncoder() constructor](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Web video codec guide](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/encode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoencoder/encode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoencoder/encode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.VideoEncoder.encode`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`encode()`** method of the [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) interface asynchronously encodes a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md).
Encoded data ([EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk)) or an error will eventually be returned via the callbacks provided to the [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) constructor.

## Syntax

```js-nolint
encode(frame)
encode(frame, options)
```

### Parameters

- `frame`
  - : A [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) object.
- `options` *[optional]*
  - : An object containing the following members:
    - `keyFrame` *[optional]*
      - : A [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md), defaulting to `false` giving the user agent flexibility to decide if this frame should be encoded as a key frame. If `true` this indicates that the given frame must be encoded as a key frame.
    - `vp9` *[optional]*
      - : Encode options for the [VP9](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md) codec.
        - `quantizer`
          - : Frame quantizer value 0 to 63. Only effective if [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) was configured with `quantizer` bitrate mode.
    - `av1` *[optional]*
      - : Encode options for the [AV1](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md) codec.
        - `quantizer`
          - : Frame quantizer value 0 to 63. Only effective if [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) was configured with `quantizer` bitrate mode.
    - `avc` *[optional]*
      - : Encode options for the [AVC (H.264)](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md) codec.
        - `quantizer`
          - : Frame quantizer value 0 to 51. Only effective if [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) was configured with `quantizer` bitrate mode.
    - `hevc` *[optional]*
      - : Encode options for the [HEVC (H.265)](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md) codec.
        - `quantizer`
          - : Frame quantizer value 0 to 51. Only effective if [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) was configured with `quantizer` bitrate mode.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [state](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/state) is not `"configured"`.
- `DataError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the given `frame` object's rotation and flip do not match the rotation and flip of the first [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) passed to `encode()` (the "active orientation").

## Examples

In the following example `encode` is passed a `VideoFrame`, and the options parameter indicating that this frame should be considered a keyframe.

```js
encoder.encode(frame, { keyFrame: true });
```

Setting per-frame QP value for encoding individual frames.

```js
const encoder = new VideoEncoder(init);
const encoderConfig = {
  codec: "vp09.00.10.08",
  width: 800,
  height: 600,
  bitrateMode: "quantizer",
  framerate: 30,
  latencyMode: "realtime",
};
encoder.configure(encoderConfig);

const encodeOptions = { keyFrame: false };
const qp = calculateQp(codec, frame);

if (codec.includes("vp09")) {
  encodeOptions.vp9 = { quantizer: qp };
} else if (codec.includes("av01")) {
  encodeOptions.av1 = { quantizer: qp };
} else if (codec.includes("avc")) {
  encodeOptions.avc = { quantizer: qp };
} else if (codec.includes("hvc1") || codec.includes("hev1")) {
  encodeOptions.hevc = { quantizer: qp };
}

encoder.encode(frame, encodeOptions);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/encode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/encode)
