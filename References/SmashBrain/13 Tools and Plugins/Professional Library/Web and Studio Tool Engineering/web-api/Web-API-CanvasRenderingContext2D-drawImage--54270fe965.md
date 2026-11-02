---
title: 'MDN — CanvasRenderingContext2D: drawImage() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bfc35013fdbce594506afee4309584d4913a09b0aad72685daca3f599effb264
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 705
---

# MDN — CanvasRenderingContext2D: drawImage() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLImageElement: Image() constructor](Web-API-HTMLImageElement-Image--199e740a34.md) · [HTMLMediaElement: readyState property](Web-API-HTMLMediaElement-readyState--7d8b248341.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/drawimage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/drawimage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.drawImage`

## Reference text

The **`CanvasRenderingContext2D.drawImage()`** method of the
Canvas 2D API provides different ways to draw an image onto the canvas.

## Syntax

```js-nolint
drawImage(image, dx, dy)
drawImage(image, dx, dy, dWidth, dHeight)
drawImage(image, sx, sy, sWidth, sHeight, dx, dy, dWidth, dHeight)
```

[Source image: drawImage](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage/canvas_drawimage.jpg)

### Parameters

- `image`
  - : An element to draw into the context. The specification permits any canvas image
    source, specifically,
    an [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md),
    an [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement),
    an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md),
    an [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md),
    an [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap),
    an [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md),
    or a [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md).
- `sx` *[optional]*
  - : The x-axis coordinate of the top left corner of the sub-rectangle of the source
    `image` to draw into the destination context. Use the 3- or 5-argument syntax
    to omit this argument.
- `sy` *[optional]*
  - : The y-axis coordinate of the top left corner of the sub-rectangle of the source
    `image` to draw into the destination context. Use the 3- or 5-argument syntax
    to omit this argument.
- `sWidth` *[optional]*
  - : The width of the sub-rectangle of the source `image` to draw into the
    destination context. If not specified, the entire rectangle from the coordinates
    specified by `sx` and `sy` to the bottom-right corner of the
    image is used. Use the 3- or 5-argument syntax to omit this argument.
    Negative values grow the sub-rectangle in the opposite direction, but pixels are always processed in the original direction and the image is not flipped.
- `sHeight` *[optional]*
  - : The height of the sub-rectangle of the source `image` to draw into the
    destination context. Use the 3- or 5-argument syntax to omit this argument.
    Negative values grow the sub-rectangle in the opposite direction, but pixels are always processed in the original direction and the image is not flipped.
- `dx`
  - : The x-axis coordinate in the destination canvas at which to place the top-left
    corner of the source `image`.
- `dy`
  - : The y-axis coordinate in the destination canvas at which to place the top-left
    corner of the source `image`.
- `dWidth`
  - : The width to draw the `image` in the destination canvas. This allows
    scaling of the drawn image. If not specified, the image is not scaled in width when
    drawn. Note that this argument is not included in the 3-argument syntax.
    Negative values grow the sub-rectangle in the opposite direction, but pixels are always processed in the original direction and the image is not flipped.
- `dHeight`
  - : The height to draw the `image` in the destination canvas. This allows
    scaling of the drawn image. If not specified, the image is not scaled in height when
    drawn. Note that this argument is not included in the 3-argument syntax.
    Negative values grow the sub-rectangle in the opposite direction, but pixels are always processed in the original direction and the image is not flipped.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when the image has no image data or if the canvas or source rectangle width or height is zero.
- `TypeMismatchError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when a `null` or `undefined` image is passed as parameter.

## Examples

### Drawing an image to the canvas

This example draws an image to the canvas using the `drawImage()` method.

#### HTML

```html
<canvas id="canvas"></canvas>
<div class="hidden">
  <img
    id="source"
    src="https://mdn.github.io/shared-assets/images/examples/rhino.jpg"
    width="300"
    height="227" />
</div>
```

```css hidden
.hidden {
  display: none;
}
```

#### JavaScript

The source image is taken from the coordinates (33, 71), with a width of 104 and a
height of 124. It is drawn to the canvas at (21, 20), where it is given a width of 87
and a height of 104.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
const image = document.getElementById("source");

image.addEventListener("load", (e) => {
  ctx.drawImage(image, 33, 71, 104, 124, 21, 20, 87, 104);
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage)

### Understanding source element size

The `drawImage()` method uses the source element's _intrinsic size in CSS
pixels_ when drawing.

For example, if you load an `Image` and specify the optional size parameters
in its [constructor](Web-API-HTMLImageElement-Image--199e740a34.md), you will
have to use the `naturalWidth` and `naturalHeight` properties of
the created instance to properly calculate things like crop and scale regions, rather
than `element.width` and `element.height`. The same goes for
`videoWidth` and `videoHeight` if the element is a
[video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element, and so on.

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const image = new Image(60, 45); // Using optional size for image
image.onload = drawImageActualSize; // Draw when image has loaded

// Load an image of intrinsic size 300x227 in CSS pixels
image.src = "https://mdn.github.io/shared-assets/images/examples/rhino.jpg";

function drawImageActualSize() {
  // Use the intrinsic size of image in CSS pixels for the canvas element
  canvas.width = this.naturalWidth;
  canvas.height = this.naturalHeight;

  // Will draw the image as 300x227, ignoring the custom size of 60x45
  // given in the constructor
  ctx.drawImage(this, 0, 0);

  // To use the custom size we'll have to specify the scale parameters
  // using the element's width and height properties - lets draw one
  // on top in the corner:
  ctx.drawImage(this, 0, 0, this.width, this.height);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage)

## Notes

- `drawImage()` only works correctly on an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)
  when its [HTMLMediaElement.readyState](Web-API-HTMLMediaElement-readyState--7d8b248341.md) is greater than 1 (i.e.,
  **seek** event fired after setting the `currentTime`
  property).
- `drawImage()` will always use the source element's _intrinsic size in
  CSS pixels_ when drawing, cropping, and/or scaling.
- In some older browser versions, `drawImage()` will ignore all EXIF
  metadata in images, including the Orientation. This behavior is especially troublesome
  on iOS devices. You should detect the Orientation yourself and use
  `rotate()` to make it right.

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
