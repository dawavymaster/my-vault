---
title: 'MDN — VideoFrame: format property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/format
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3bf34d04c27952146f66303c3aea4a2742bf81de22f99f5da96fb0bfe0a0fd5b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 694
---

# MDN — VideoFrame: format property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/format) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/format/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoframe/format/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.VideoFrame.format`

## Reference text

*[worker availability: see upstream page]*

The **`format`** property of the [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) interface returns the pixel format of the `VideoFrame`.

## Value

A string containing a video pixel format, one of:

- `"I420"`
  - : Also known as _Planar YUV 4:2:0_, this format is composed of three distinct planes, one plane of luma and two planes of chroma, denoted Y, U and V, and present in this order. The U and V planes are sub-sampled horizontally and vertically by a factor of 2 compared to the Y plane. Each sample in this format is 8 bits.
- `"I420P10"`
  - : Also known as _Planar YUV 4:2:0_ 10-bit, this format is composed of three distinct planes: one plane of luma and two planes of chroma — denoted Y, U and V, and present in that order. The U and V planes are sub-sampled horizontally and vertically by a factor of 2 compared to the Y plane. Each sample in this format is 10 bits, encoded as a 16-bit integer in little-endian byte order.
- `"I420P12"`
  - : Also known as _Planar YUV 4:2:0_ 12-bit, this format is composed of three distinct planes: one plane of luma and two planes of chroma — denoted Y, U and V, and present in this order. The U and V planes are sub-sampled horizontally and vertically by a factor of 2 compared to the Y plane. Each sample in this format is 12 bits, encoded as a 16-bit integer in little-endian byte order.
- `"I420A"`
  - : Also known as _Planar YUV 4:2:0 with an alpha channel_, this format is composed of four distinct planes, one plane of Luma, two planes of Chroma, denoted Y, U and V, and one place of alpha values, all present in this order. The U and V planes are sub-sampled horizontally and vertically by a factor of 2 compared to the Y and Alpha planes. Each sample in this format is 8 bits.
- `"I422"`
  - : Also known as _Planar YUV 4:2:2_, this format is composed of three distinct planes, one plane of Luma and two planes of Chroma, denoted Y, U and V, and present in this order. The U and V planes are sub-sampled horizontally by a factor of 2 compared to the Y plane, and not sub-sampled vertically. Each sample in this format is 8 bits.
- `"I444"`
  - : Also known as _Planar YUV 4:4:4_, this format is composed of three distinct planes, one plane of Luma and two planes of Chroma, denoted Y, U and V, and present in this order. Each sample in this format is 8 bits. This format does not use sub-sampling.
- `"NV12"`
  - : This format is composed of two distinct planes, one plane of Luma and then another plane for the two Chroma components. The two planes are present in this order, and are referred to as respectively the Y plane and the UV plane. The U and V components are sub-sampled horizontally and vertically by a factor of 2 compared to the components in the Y planes. Each sample in this format is 8 bits.
- `"RGBA"`
  - : This format is composed of a single plane, that encodes four components: red, green, blue, and an alpha value, present in this order. Each sample in this format is 8 bits, and each pixel is therefore 32 bits.
- `"RGBX"`
  - : This format is composed of a single plane, that encodes four components: Red, Green, Blue, and a padding value, present in this order. Each sample in this format is 8 bits. The fourth element in each pixel is to be ignored, the image is always fully opaque.
- `"BGRA"`
  - : This format is composed of a single plane, that encodes four components: Blue, Green, Red, and an alpha value, present in this order. Each sample in this format is 8 bits.
- `"BGRX"`
  - : This format is composed of a single plane, that encodes four components: Blue, Green, Red, and a padding value, present in this order. Each sample in this format is 8 bits. The fourth element in each pixel is to be ignored, the image is always fully opaque.

## Examples

The following example prints the `format` to the console.

```js
console.log(VideoFrame.format);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/format)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/format)
