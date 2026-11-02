---
title: 'MDN — CanvasRenderingContext2D: putImageData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff851c0c8692cd17d415959cd0baf895006581788929f8e8b66e984f39968fdf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — CanvasRenderingContext2D: putImageData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: fillRect() method](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md) · [CanvasRenderingContext2D: getImageData() method](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) · [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [ImageData](Web-API-ImageData--97303801ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/putimagedata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/putimagedata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.putImageData`

## Reference text

The **`CanvasRenderingContext2D.putImageData()`**
method of the Canvas 2D API paints data from the given [ImageData](Web-API-ImageData--97303801ed.md) object
onto the canvas. If a dirty rectangle is provided, only the pixels from that rectangle
are painted. This method is not affected by the canvas transformation matrix.

> [!NOTE]
> Image data can be retrieved from a canvas using the
> [getImageData()](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) method.

You can find more information about `putImageData()` and general
manipulation of canvas contents in the article [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md).

## Syntax

```js-nolint
putImageData(imageData, dx, dy)
putImageData(imageData, dx, dy, dirtyX, dirtyY, dirtyWidth, dirtyHeight)
```

### Parameters

- `imageData`
  - : An [ImageData](Web-API-ImageData--97303801ed.md) object containing the array of pixel values.
- `dx`
  - : Horizontal position (x coordinate) at which to place the image data in the
    destination canvas.
- `dy`
  - : Vertical position (y coordinate) at which to place the image data in the destination
    canvas.
- `dirtyX` *[optional]*
  - : Horizontal position (x coordinate) of the top-left corner from which the image data
    will be extracted. Defaults to `0`.
- `dirtyY` *[optional]*
  - : Vertical position (y coordinate) of the top-left corner from which the image data
    will be extracted. Defaults to `0`.
- `dirtyWidth` *[optional]*
  - : Width of the rectangle to be painted. Defaults to the width of the image data.
- `dirtyHeight` *[optional]*
  - : Height of the rectangle to be painted. Defaults to the height of the image data.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if any of the arguments is infinite.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `ImageData` object's data has been detached.

## Examples

### Understanding putImageData

To understand what this algorithm does under the hood, here is an implementation on top
of [CanvasRenderingContext2D.fillRect()](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md).

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

function putImageData(
  ctx,
  imageData,
  dx,
  dy,
  dirtyX = 0,
  dirtyY = 0,
  dirtyWidth = imageData.width,
  dirtyHeight = imageData.height,
) {
  const data = imageData.data;
  const height = imageData.height;
  const width = imageData.width;
  const limitBottom = dirtyY + dirtyHeight;
  const limitRight = dirtyX + dirtyWidth;
  for (let y = dirtyY; y < limitBottom; y++) {
    for (let x = dirtyX; x < limitRight; x++) {
      const pos = y * width + x;
      ctx.fillStyle = `rgb(${data[pos * 4 + 0]} ${data[pos * 4 + 1]}
      ${data[pos * 4 + 2]} / ${data[pos * 4 + 3] / 255})`;
      ctx.fillRect(x + dx, y + dy, 1, 1);
    }
  }
}

// Draw content onto the canvas
ctx.fillRect(0, 0, 100, 100);
// Create an ImageData object from it
const imagedata = ctx.getImageData(0, 0, 100, 100);
// use the putImageData function that illustrates how putImageData works
putImageData(ctx, imagedata, 150, 0, 50, 50, 25, 25);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData)

### Data loss due to browser optimization

> [!WARNING]
> Due to the lossy nature of converting to and from premultiplied alpha color values,
> pixels that have just been set using `putImageData()` might be returned to
> an equivalent `getImageData()` as different values.

#### JavaScript

```js
const canvas = document.createElement("canvas");
canvas.width = 1;
canvas.height = 1;
const context = canvas.getContext("2d");
const imgData = context.getImageData(0, 0, canvas.width, canvas.height);
const pixels = imgData.data;
pixels[0 + 0] = 1;
pixels[0 + 1] = 127;
pixels[0 + 2] = 255;
pixels[0 + 3] = 1;
console.log("before:", pixels);
context.putImageData(imgData, 0, 0);
const imgData2 = context.getImageData(0, 0, canvas.width, canvas.height);
const pixels2 = imgData2.data;
console.log("after:", pixels2);
```

The output might look like:

```plain
before: Uint8ClampedArray(4) [ 1, 127, 255, 1 ]
after: Uint8ClampedArray(4) [ 255, 255, 255, 1 ]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/putImageData)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [ImageData](Web-API-ImageData--97303801ed.md) object
- [CanvasRenderingContext2D.getImageData()](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md)
- [Pixel manipulation with canvas](Web-API-Canvas_API-Tutorial-Pixel_manipulation_with_canvas--395155e123.md)
