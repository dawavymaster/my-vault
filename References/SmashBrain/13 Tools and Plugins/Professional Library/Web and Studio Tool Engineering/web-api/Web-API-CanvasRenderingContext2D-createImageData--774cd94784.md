---
title: 'MDN — CanvasRenderingContext2D: createImageData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: afa68d83668512d7f021dc9dfc9cebab5ed4589f74c9b7b815960f30c14fca91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 364
---

# MDN — CanvasRenderingContext2D: createImageData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ImageData](Web-API-ImageData--97303801ed.md) · [ImageData: data property](Web-API-ImageData-data--1bd91fe72b.md) · [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createimagedata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createimagedata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.createImageData`

## Reference text

The **`CanvasRenderingContext2D.createImageData()`** method of
the Canvas 2D API creates a new, blank [ImageData](Web-API-ImageData--97303801ed.md) object with the
specified dimensions. All of the pixels in the new object are transparent black.

## Syntax

```js-nolint
createImageData(width, height)
createImageData(width, height, settings)
createImageData(imagedata)
```

### Parameters

- `width`
  - : The width to give the new `ImageData` object. A negative value flips the
    rectangle around the vertical axis.
- `height`
  - : The height to give the new `ImageData` object. A negative value flips the
    rectangle around the horizontal axis.
- `settings` *[optional]*
  - : An object with the following properties:
    - `colorSpace`
      - : Specifies the color space of the image data. Can be set to `"srgb"` for the [sRGB color space](https://en.wikipedia.org/wiki/SRGB) or `"display-p3"` for the [display-p3 color space](https://en.wikipedia.org/wiki/DCI-P3).
    - `pixelFormat`
      - : Specifies the pixel format. Possible values:
        - `"rgba-unorm8"`, for RGBA with 8 bit per component unsigned normalized format, using a [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md).
        - `"rgba-float16"`, for RGBA with 16 bits per component, using a [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md). Floating-point pixel values allow representing colors in arbitrarily wide gamuts and high dynamic range (HDR).
- `imagedata`
  - : An existing `ImageData` object from which to copy the width and height.
    The image itself is **not** copied.

### Return value

A new [ImageData](Web-API-ImageData--97303801ed.md) object with the specified width and height. The new
object is filled with transparent black pixels.

### Exceptions

- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either of the `width` or `height` arguments is zero.

## Examples

### Creating a blank ImageData object

This snippet creates a blank `ImageData` object using the
`createImageData()` method.

```html
<canvas id="canvas"></canvas>
```

The generated object is 100 pixels wide and 50 pixels tall, making 5,000 pixels in all.
Each pixel within an `ImageData` object consists of four array values, so the
object's [data](Web-API-ImageData-data--1bd91fe72b.md) property has a length of 4 × 5,000, or
20,000.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const imageData = ctx.createImageData(100, 50);
console.log(imageData);
// ImageData { width: 100, height: 50, data: Uint8ClampedArray[20000] }
```

### Filling a blank ImageData object

This example creates and fills a new `ImageData` object with purple pixels.

```html
<canvas id="canvas"></canvas>
```

Since each pixel consists of four values, the `for` loop iterates by
multiples of four. The array values associated with each pixel are R (red), G (green), B
(blue), and A (alpha), in that order.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const imageData = ctx.createImageData(100, 100);

// Iterate through every pixel
for (let i = 0; i < imageData.data.length; i += 4) {
  // Modify pixel data
  imageData.data[i + 0] = 190; // R value
  imageData.data[i + 1] = 0; // G value
  imageData.data[i + 2] = 210; // B value
  imageData.data[i + 3] = 255; // A value
}

// Draw image data to the canvas
ctx.putImageData(imageData, 20, 20);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData)

### More examples

For more examples using `createImageData()` and the `ImageData`
object, see [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md) and [ImageData.data](Web-API-ImageData-data--1bd91fe72b.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createImageData)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [ImageData](Web-API-ImageData--97303801ed.md)
- [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md)
