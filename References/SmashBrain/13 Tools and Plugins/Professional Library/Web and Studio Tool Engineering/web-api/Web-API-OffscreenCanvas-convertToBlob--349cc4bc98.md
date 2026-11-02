---
title: 'MDN — OffscreenCanvas: convertToBlob() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/convertToBlob
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6656b24d6d54c6bd320e70080dc74407a36cf9cfd61f8287bc5c1c9c33d21a6d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — OffscreenCanvas: convertToBlob() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/convertToBlob) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/converttoblob/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvas/converttoblob/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.OffscreenCanvas.convertToBlob`

## Reference text

*[worker availability: see upstream page]*

The **`OffscreenCanvas.convertToBlob()`** method creates a [Blob](Web-API-Blob--ebae84163e.md) object representing the image contained in the canvas.

The desired file format and image quality may be specified.
If the file format is not specified, or if the given format is not supported, then the data will be exported as `image/png`.
Browsers are required to support `image/png`; many will support additional formats including `image/jpeg` and `image/webp`.

The created image will have a resolution of 96dpi for file formats that support encoding resolution metadata.

## Syntax

```js-nolint
convertToBlob()
convertToBlob(options)
```

### Parameters

- `options` *[optional]*
  - : An object with the following properties:
    - `type`
      - : A string indicating the image format.
        The default type is `image/png`; this image format will be also used if the specified type is not supported.
    - `quality`
      - : A [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) between `0` and `1` indicating the image quality to be used when creating images using file formats that support lossy compression (such as `image/jpeg` or `image/webp`).
        A user agent will use its default quality value if this option is not specified, or if the number is outside the allowed range.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returning a [Blob](Web-API-Blob--ebae84163e.md) object representing the image contained in the canvas.

### Exceptions

The promise may be rejected with the following exceptions:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The `OffscreenCanvas` is not detached; in other words it still associated with the DOM and not the current worker.

- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The canvas context mode is 2d and the bitmap is not origin-clean; at least some of its contents have or may have been loaded from a site other than the one from which the document itself was loaded.

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The canvas bitmap has no pixels (either the horizontal or vertical dimension is zero).

- `EncodingError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The blob could not be created due to an encoding error.

## Examples

```js
const offscreen = new OffscreenCanvas(256, 256);
const gl = offscreen.getContext("webgl");

// Perform some drawing using the gl context

offscreen.convertToBlob().then((blob) => console.log(blob));
// Blob { size: 334, type: "image/png" }
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/convertToBlob)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvas/convertToBlob)

## See also

- The interface defining this method, [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md).
