---
title: 'MDN — WorkerGlobalScope: createImageBitmap() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/createImageBitmap
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f0222e65e3e6b2aecf39b825cc707055e1ea404db44cca3a479a9d8dec9719b8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 328
---

# MDN — WorkerGlobalScope: createImageBitmap() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [CanvasRenderingContext2D: drawImage() method](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [ImageData](Web-API-ImageData--97303801ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/createImageBitmap) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/createimagebitmap/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/createimagebitmap/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.createImageBitmap`

## Reference text

*[worker availability: see upstream page]*

The **`createImageBitmap()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface creates a bitmap from a given source, optionally cropped to contain only a portion of that source.
It accepts a variety of different image sources, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap).

## Syntax

```js-nolint
createImageBitmap(image)
createImageBitmap(image, options)
createImageBitmap(image, sx, sy, sw, sh)
createImageBitmap(image, sx, sy, sw, sh, options)
```

### Parameters

- `image`
  - : An image source, which can be any one of the following:
    - [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md)
    - [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement)
    - [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)
    - [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
    - [Blob](Web-API-Blob--ebae84163e.md)
    - [ImageData](Web-API-ImageData--97303801ed.md)
    - [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
    - [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
    - [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)
- `sx`
  - : The x coordinate of the reference point of the rectangle from which the `ImageBitmap` will be extracted.
- `sy`
  - : The y coordinate of the reference point of the rectangle from which the `ImageBitmap` will be extracted.
- `sw`
  - : The width of the rectangle from which the `ImageBitmap` will be extracted.
    This value can be negative.
- `sh`
  - : The height of the rectangle from which the `ImageBitmap` will be extracted. This value can be negative.
- `options` *[optional]*
  - : An object that sets options for the image's extraction.
    The available options are:
    - `imageOrientation`
      - : Specifies how the bitmap image should be oriented.
        - `from-image`
          - : Image oriented according to EXIF orientation metadata, if present (default).
        - `flipY`
          - : Image oriented according to EXIF orientation metadata, if present, and then flipped vertically.
        - `none`
          - : Image oriented according to image encoding, ignoring any metadata about the orientation (such as EXIF metadata, that might be added to an image to indicate that the camera was turned sideways to capture the image in portrait mode).

    - `premultiplyAlpha`
      - : Specifies whether the bitmap's color channels should be premultiplied by the alpha channel.
        One of `none`, `premultiply`, or `default` (default).
    - `colorSpaceConversion`
      - : Specifies whether the image should be decoded using color space conversion.
        Either `none` or `default` (default).
        The value `default` indicates that implementation-specific behavior is used.
    - `resizeWidth`
      - : A long integer that indicates the output width.
    - `resizeHeight`
      - : A long integer that indicates the output height.
    - `resizeQuality`
      - : Specifies the algorithm to be used for resizing the input to match the output dimensions.
        One of `pixelated`, `low` (default), `medium`, or `high`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which resolves to an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap) object containing bitmap data from the given rectangle.

## Examples

See [Window.createImageBitmap()](Web-API-Window-createImageBitmap--1065e2af18.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/createImageBitmap)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/createImageBitmap)

## See also

- [Window.createImageBitmap()](Web-API-Window-createImageBitmap--1065e2af18.md)
- [CanvasRenderingContext2D.drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md)
- [ImageData](Web-API-ImageData--97303801ed.md)
