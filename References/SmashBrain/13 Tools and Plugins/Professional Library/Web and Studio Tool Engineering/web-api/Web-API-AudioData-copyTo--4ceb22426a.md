---
title: 'MDN — AudioData: copyTo() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioData/copyTo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2c821e7bb451d0c06632cb4545c7bb2bd7eaf09c83c8743a05459d4d2b9c458
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — AudioData: copyTo() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioData](Web-API-AudioData--30f7a6d2d5.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/copyTo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiodata/copyto/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audiodata/copyto/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioData.copyTo`

## Reference text

*[worker availability: see upstream page]*

The **`copyTo()`** method of the [AudioData](Web-API-AudioData--30f7a6d2d5.md) interface copies a plane of an `AudioData` object to a destination buffer.

## Syntax

```js-nolint
copyTo(destination, options)
```

### Parameters

- `destination`
  - : An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) to copy the plane to.
- `options`
  - : An object containing the following:
    - `planeIndex`
      - : The index of the plane to copy from.
    - `frameOffset` *[optional]*
      - : An integer giving the offset of the first frame to copy within the plane. Defaults to `0`.
    - `frameCount` *[optional]*
      - : An integer giving the number of frames to copy. If omitted, all frames from `frameOffset` to the end of the plane are copied.
    - `format` *[optional]*
      - : A string indicating the audio format that the source samples should be converted to when copied to the destination.
        This can be any of the values: `"u8"`, `"s16"`, `"s32"`, `"f32"`, `"u8-planar"`, `"s16-planar"`, `"s32-planar"`, and `"f32-planar"` (see [AudioData.format](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/format) for more information).
        Note that `"f32-planar"` must be supported.
        If omitted, the samples are copied in the `AudioData`'s own format.

### Return value

Undefined.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `AudioData` object has been [transferred](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if one of the following conditions is met:
    - The length of the sample is longer than the destination length.
    - The format of the `AudioData` object describes a planar format, but `options.planeIndex` is outside of the number of planes available.
    - The format of the `AudioData` object describes an interleaved format, but `options.planeIndex` is greater than `0`.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the specified [`format`](#format) to convert the data to is not supported.

## Examples

The following example copies the plane at index `1` to a destination buffer.

```js
AudioData.copyTo(AudioBuffer, { planeIndex: 1 });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/copyTo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioData/copyTo)
