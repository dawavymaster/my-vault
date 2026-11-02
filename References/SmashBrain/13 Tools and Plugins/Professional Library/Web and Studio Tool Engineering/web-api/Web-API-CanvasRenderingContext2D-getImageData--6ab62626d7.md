---
title: 'MDN — CanvasRenderingContext2D: getImageData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 873789de3e49c8d5a3eebd79a5846d7f43ed1376b9854afcbe712f3454b1dad0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 548
---

# MDN — CanvasRenderingContext2D: getImageData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: putImageData() method](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md) · [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ImageData](Web-API-ImageData--97303801ed.md) · [Use cross-origin images in a canvas](../web-html/Web-HTML-How_to-CORS_enabled_image--c7544e165a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/getimagedata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/getimagedata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.getImageData`

## Reference text

The [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) method
**`getImageData()`** of the Canvas 2D API returns an
[ImageData](Web-API-ImageData--97303801ed.md) object representing the underlying pixel data for a specified
portion of the canvas.

This method is not affected by the canvas's transformation matrix. If the specified
rectangle extends outside the bounds of the canvas, the pixels outside the canvas are
transparent black in the returned `ImageData` object.

> [!NOTE]
> Image data can be painted onto a canvas using the
> [putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md) method.

You can find more information about `getImageData()` and general
manipulation of canvas contents in [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md).

## Syntax

```js-nolint
getImageData(sx, sy, sw, sh)
getImageData(sx, sy, sw, sh, settings)
```

### Parameters

- `sx`
  - : The x-axis coordinate of the top-left corner of the rectangle from which the
    `ImageData` will be extracted.
- `sy`
  - : The y-axis coordinate of the top-left corner of the rectangle from which the
    `ImageData` will be extracted.
- `sw`
  - : The width of the rectangle from which the `ImageData` will be extracted.
    Positive values are to the right, and negative to the left.
- `sh`
  - : The height of the rectangle from which the `ImageData` will be extracted.
    Positive values are down, and negative are up.
- `settings` *[optional]*
  - : An object with the following properties:
    - `colorSpace`
      - : Specifies the color space of the image data. Can be set to `"srgb"` for the [sRGB color space](https://en.wikipedia.org/wiki/SRGB) or `"display-p3"` for the [display-p3 color space](https://en.wikipedia.org/wiki/DCI-P3).
    - `pixelFormat`
      - : Specifies the pixel format. Possible values:
        - `"rgba-unorm8"`, for RGBA with 8 bit per component unsigned normalized format, using a [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md).
        - `"rgba-float16"`, for RGBA with 16 bits per component, using a [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md). Floating-point pixel values allow representing colors in arbitrarily wide gamuts and high dynamic range (HDR).

### Return value

An [ImageData](Web-API-ImageData--97303801ed.md) object containing the image data for the rectangle of the
canvas specified. The coordinates of the rectangle's top-left corner are
`(sx, sy)`, while the coordinates of the bottom corner are
`(sx + sw - 1, sy + sh - 1)`.

> [!NOTE]
> With certain privacy settings (such as fingerprinting protection), random subtle noise is introduced to the `getImageData()` result to prevent the website from inferring the user's rendering device. Therefore, `putImageData()` and `getImageData()` may not round-trip.

### Exceptions

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either `sw` or `sh` is zero.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The canvas contains or may contain pixels which were loaded from an origin other
    than the one from which the document itself was loaded.
    To avoid a `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md) being thrown in this situation,
    configure CORS to allow the source image to be used in this way.
    See [Allowing cross-origin use of images and canvas](../web-html/Web-HTML-How_to-CORS_enabled_image--c7544e165a.md).

## Examples

### Getting image data from a canvas

This example draws an image, and then uses `getImageData()` to grab a
portion of the canvas.

We use `getImageData()` to extract a slice of the image, starting at `(10, 20)`, with a width of `80` and a height of `230`. We then draw this slice three times, positioning the slices progressively below and to the right of the last slice.

#### HTML

```html
<canvas id="canvas" width="700" height="400"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const image = new Image();
image.src = "plumeria.jpg";
image.addEventListener("load", () => {
  ctx.drawImage(image, 0, 0, 233, 320);

  const imageData = ctx.getImageData(10, 20, 80, 230);
  ctx.putImageData(imageData, 260, 0);
  ctx.putImageData(imageData, 380, 50);
  ctx.putImageData(imageData, 500, 100);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData)

### Color space conversion

The optional `colorSpace` setting allows you to get image data in the desired format.

```js
const context = canvas.getContext("2d", { colorSpace: "display-p3" });
context.fillStyle = "color(display-p3 0.5 0 0)";
context.fillRect(0, 0, 10, 10);

// Get ImageData converted to sRGB
const imageData = context.getImageData(0, 0, 1, 1, { colorSpace: "srgb" });
console.log(imageData.colorSpace); // "srgb"
```

### Getting data in different pixel formats

The optional `pixelFormat` setting allows you to get image data in the desired pixel format.

```js
const context = canvas.getContext("2d");

const defaultImageData = context.getImageData(0, 0, 1, 1);
console.log(defaultImageData.pixelFormat); // "rgba-unorm8"

const float16ImageData = context.getImageData(0, 0, 1, 1, {
  pixelFormat: "rgba-float16",
});
console.log(float16ImageData.pixelFormat); // "rgba-float16"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getImageData)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [ImageData](Web-API-ImageData--97303801ed.md) object
- [CanvasRenderingContext2D.putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md)
- [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md)
