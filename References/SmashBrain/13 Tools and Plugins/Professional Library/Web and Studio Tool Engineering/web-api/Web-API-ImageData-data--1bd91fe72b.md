---
title: 'MDN — ImageData: data property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ImageData/data
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1608c10d3506cf9b2249fda2b556354f0af8f3404fa46eca358048cea74b6640
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 218
---

# MDN — ImageData: data property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: createImageData() method](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md) · [CanvasRenderingContext2D: putImageData() method](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md) · [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md) · [ImageData](Web-API-ImageData--97303801ed.md) · [ImageData: pixelFormat property](Web-API-ImageData-pixelFormat--64f3108826.md) · [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/data) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/data/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/imagedata/data/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ImageData.data`

## Reference text

*[worker availability: see upstream page]*

The readonly **`ImageData.data`** property returns a
[Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md) or [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) that contains the [ImageData](Web-API-ImageData--97303801ed.md) object's
pixel data. Data is stored as a one-dimensional array in the RGBA order.

## Value

The type depends on the [ImageData.pixelFormat](Web-API-ImageData-pixelFormat--64f3108826.md) used:

- A [Uint8ClampedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8ClampedArray--5ba07a486b.md) if the `pixelFormat` is `"rgba-unorm8"`.
- A [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) if the `pixelFormat` is `"rgba-float16"`.

## Examples

### Getting an ImageData object's pixel data

This example creates an `ImageData` object that is 100 pixels wide and 100
pixels tall, making 10,000 pixels in all. The `data` array stores four values
for each pixel, making 4 x 10,000, or 40,000 values in all.

```js
let imageData = new ImageData(100, 100);
console.log(imageData.data); // Uint8ClampedArray[40000]
console.log(imageData.data.length); // 40000
```

If the `ImageData` object is set up for floating-point pixels — for example, for high dynamic range (HDR) images —`data` will be a [Float16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float16Array--b979a13cdf.md) instead.

```js
let floatArray = new Float16Array(4 * 200 * 200);
let imageData = new ImageData(floatArray, 200, 200, {
  pixelFormat: "rgba-float16",
});
console.log(imageData.data); // Float16Array
```

### Filling a blank ImageData object

This example creates and fills a new `ImageData` object with colorful
pixels.

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

Since each pixel consists of four values within the `data` array, the
`for` loop iterates by multiples of four. The values associated with each
pixel are R (red), G (green), B (blue), and A (alpha), in that order.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const imageData = ctx.createImageData(100, 100);

// Fill the array with RGBA values
for (let i = 0; i < imageData.data.length; i += 4) {
  // Percentage in the x direction, times 255
  let x = ((i % 400) / 400) * 255;
  // Percentage in the y direction, times 255
  let y = (Math.ceil(i / 400) / 100) * 255;

  // Modify pixel data
  imageData.data[i + 0] = x; // R value
  imageData.data[i + 1] = y; // G value
  imageData.data[i + 2] = 255 - x; // B value
  imageData.data[i + 3] = 255; // A value
}

// Draw image data to the canvas
ctx.putImageData(imageData, 20, 20);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/data)

### More examples

For more examples using `ImageData.data`, see [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md),
[CanvasRenderingContext2D.createImageData()](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md), and
[CanvasRenderingContext2D.putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/data)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/data)

## See also

- [ImageData.height](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/height)
- [ImageData.width](https://developer.mozilla.org/en-US/docs/Web/API/ImageData/width)
- [ImageData](Web-API-ImageData--97303801ed.md)
- [CanvasRenderingContext2D.createImageData()](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md)
- [CanvasRenderingContext2D.putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md)
- [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md)
