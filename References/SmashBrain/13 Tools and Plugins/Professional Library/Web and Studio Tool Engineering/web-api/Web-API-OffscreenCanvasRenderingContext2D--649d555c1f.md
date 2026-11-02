---
title: MDN — OffscreenCanvasRenderingContext2D
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvasRenderingContext2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa95a4baedca1842f09f63e29a2eb396ffc8e7d8a66337e2c1061f4f617d0d39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1520
---

# MDN — OffscreenCanvasRenderingContext2D

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: arc() method](Web-API-CanvasRenderingContext2D-arc--9841c31152.md) · [CanvasRenderingContext2D: arcTo() method](Web-API-CanvasRenderingContext2D-arcTo--e92030bcae.md) · [CanvasRenderingContext2D: bezierCurveTo() method](Web-API-CanvasRenderingContext2D-bezierCurveTo--a1b23ed052.md) · [CanvasRenderingContext2D: clearRect() method](Web-API-CanvasRenderingContext2D-clearRect--4364053a5a.md) · [CanvasRenderingContext2D: clip() method](Web-API-CanvasRenderingContext2D-clip--6f7c35a696.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvasRenderingContext2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvasrenderingcontext2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/offscreencanvasrenderingcontext2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.OffscreenCanvasRenderingContext2D`

## Reference text

*[worker availability: see upstream page]*

The **`OffscreenCanvasRenderingContext2D`** interface is a [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) rendering context for drawing to the bitmap of an `OffscreenCanvas` object.
It is similar to the `CanvasRenderingContext2D` object, with the following differences:

- there is no support for user-interface features (`drawFocusIfNeeded`)
- its `canvas` attribute refers to an `OffscreenCanvas` object rather than a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element
- the bitmap for the placeholder [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element belonging to the `OffscreenCanvas` object is updated during the rendering update of the `Window` or `Worker` that owns the `OffscreenCanvas`

## Example

The following code snippet creates a [Worker](Web-API-Worker--631c914a06.md) object using the [Worker()](Web-API-Worker-Worker--4ec6c69720.md) constructor.
The `transferControlToOffscreen()` method is used to get an `OffscreenCanvas` object from the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element so it can be transferred to the worker:

```js
const canvas = document.getElementById("canvas");
const offscreen = canvas.transferControlToOffscreen();
const worker = new Worker("worker.js");
worker.postMessage({ canvas: offscreen }, [offscreen]);
```

In the worker thread, we can use the `OffscreenCanvasRenderingContext2D` to draw to the bitmap of the `OffscreenCanvas` object:

```js
onmessage = (event) => {
  const canvas = event.data.canvas;
  const offCtx = canvas.getContext("2d");
  // draw to the offscreen canvas context
  offCtx.fillStyle = "red";
  offCtx.fillRect(0, 0, 100, 100);
};
```

For a full example, see our [OffscreenCanvas worker example](https://github.com/mdn/dom-examples/tree/main/web-workers/offscreen-canvas-worker) ([run OffscreenCanvas worker](https://mdn.github.io/dom-examples/web-workers/offscreen-canvas-worker/)).

## Additional methods

The following method is new to the `OffscreenCanvasRenderingContext2D` interface and does not exist in the `CanvasRenderingContext2D` interface:

- [commit()](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvasRenderingContext2D/commit) *[deprecated]* [Upstream template: non-standard_inline]
  - : Pushes the rendered image to the context's `OffscreenCanvas` object's placeholder [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.

## Unsupported features

The following user interface method is **not supported** by the `OffscreenCanvasRenderingContext2D` interface:

- [CanvasRenderingContext2D.drawFocusIfNeeded()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawFocusIfNeeded)
  - : If a given element is focused, this method draws a focus ring around the current path.

## Inherited properties and methods

_The following properties and methods are inherited from [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md). They have the same usage as in `CanvasRenderingContext2D`_

### Context

- [CanvasRenderingContext2D.getContextAttributes()](Web-API-CanvasRenderingContext2D-getContextAttributes--c251607bef.md) *[experimental]*
  - : Returns an object containing the actual context attributes. Context attributes can be requested with [OffscreenCanvas.getContext()](Web-API-OffscreenCanvas-getContext--b77565b267.md).
- [CanvasRenderingContext2D.isContextLost()](Web-API-CanvasRenderingContext2D-isContextLost--2ad0d7e195.md)
  - : Returns `true` if the rendering context was lost.

### Drawing rectangles

- [CanvasRenderingContext2D.clearRect()](Web-API-CanvasRenderingContext2D-clearRect--4364053a5a.md)
  - : Sets all pixels in the rectangle defined by starting point _(x, y)_ and size _(width, height)_ to transparent black, erasing any previously drawn content.
- [CanvasRenderingContext2D.fillRect()](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md)
  - : Draws a filled rectangle at _(x, y)_ position whose size is determined by _width_ and _height_.
- [CanvasRenderingContext2D.strokeRect()](Web-API-CanvasRenderingContext2D-strokeRect--7e3b2d5856.md)
  - : Paints a rectangle which has a starting point at _(x, y)_ and has a _w_ width and an _h_ height onto the canvas, using the current stroke style.

### Drawing text

The following methods and properties control drawing text. See also the [TextMetrics](Web-API-TextMetrics--17c197bd54.md) object for text properties.

- [CanvasRenderingContext2D.fillText()](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md)
  - : Draws (fills) a given text at the given (x, y) position.
- [CanvasRenderingContext2D.strokeText()](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md)
  - : Draws (strokes) a given text at the given (x, y) position.
- [CanvasRenderingContext2D.measureText()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/measureText)
  - : Returns a [TextMetrics](Web-API-TextMetrics--17c197bd54.md) object.
- [CanvasRenderingContext2D.textRendering](Web-API-CanvasRenderingContext2D-textRendering--ddabd622d0.md)
  - : Text rendering. Possible values: `auto` (default), `optimizeSpeed`, `optimizeLegibility`,

### Line styles

The following methods and properties control how lines are drawn.

- [CanvasRenderingContext2D.lineWidth](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineWidth)
  - : Width of lines. Default `1.0`.
- [CanvasRenderingContext2D.lineCap](Web-API-CanvasRenderingContext2D-lineCap--ddc20280bd.md)
  - : Type of endings on the end of lines. Possible values: `butt` (default), `round`, `square`.
- [CanvasRenderingContext2D.lineJoin](Web-API-CanvasRenderingContext2D-lineJoin--b068e82587.md)
  - : Defines the type of corners where two lines meet. Possible values: `round`, `bevel`, `miter` (default).
- [CanvasRenderingContext2D.miterLimit](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/miterLimit)
  - : Miter limit ratio. Default `10`.
- [CanvasRenderingContext2D.getLineDash()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/getLineDash)
  - : Returns the current line dash pattern array containing an even number of non-negative numbers.
- [CanvasRenderingContext2D.setLineDash()](Web-API-CanvasRenderingContext2D-setLineDash--686f82a9ab.md)
  - : Sets the current line dash pattern.
- [CanvasRenderingContext2D.lineDashOffset](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineDashOffset)
  - : Specifies where to start a dash array on a line.

### Text styles

The following properties control how text is laid out.

- [CanvasRenderingContext2D.font](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/font)
  - : Font setting. Default value `10px sans-serif`.
- [CanvasRenderingContext2D.textAlign](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md)
  - : Text alignment setting. Possible values: `start` (default), `end`, `left`, `right`, `center`.
- [CanvasRenderingContext2D.textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md)
  - : Baseline alignment setting. Possible values: `top`, `hanging`, `middle`, `alphabetic` (default), `ideographic`, `bottom`.
- [CanvasRenderingContext2D.direction](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/direction)
  - : Directionality. Possible values: `ltr`, `rtl`, `inherit` (default).
- [CanvasRenderingContext2D.letterSpacing](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/letterSpacing)
  - : Letter spacing. Default: `0px`.
- [CanvasRenderingContext2D.fontKerning](Web-API-CanvasRenderingContext2D-fontKerning--ca525ff9a7.md)
  - : Font kerning. Possible values: `auto` (default), `normal`, `none`.
- [CanvasRenderingContext2D.fontStretch](Web-API-CanvasRenderingContext2D-fontStretch--138d2129d4.md)
  - : Font stretch. Possible values: `ultra-condensed`, `extra-condensed`, `condensed`, `semi-condensed`, `normal` (default), `semi-expanded`, `expanded`, `extra-expanded`, `ultra-expanded`.
- [CanvasRenderingContext2D.fontVariantCaps](Web-API-CanvasRenderingContext2D-fontVariantCaps--904baf8a4e.md)
  - : Font variant caps. Possible values: `normal` (default), `small-caps`, `all-small-caps`, `petite-caps`, `all-petite-caps`, `unicase`, `titling-caps`.
- [CanvasRenderingContext2D.textRendering](Web-API-CanvasRenderingContext2D-textRendering--ddabd622d0.md) *[experimental]*
  - : Text rendering. Possible values: `auto` (default), `optimizeSpeed`, `optimizeLegibility`, `geometricPrecision`.
- [CanvasRenderingContext2D.wordSpacing](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/wordSpacing)
  - : Word spacing. Default value: `0px`
- [CanvasRenderingContext2D.lang](Web-API-CanvasRenderingContext2D-lang--3111255c54.md)
  - : Gets or sets the language of the canvas drawing context.

### Fill and stroke styles

Fill styling is used for colors and styles inside shapes and stroke styling is used for the lines around shapes.

- [CanvasRenderingContext2D.fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md)
  - : Color or style to use inside shapes. Default to `black`.
- [CanvasRenderingContext2D.strokeStyle](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md)
  - : Color or style to use for the lines around shapes. Default to `black`.

### Gradients and patterns

- [CanvasRenderingContext2D.createConicGradient()](Web-API-CanvasRenderingContext2D-createConicGradient--44fa0e6878.md)
  - : Creates a conic gradient around a point given by coordinates represented by the parameters.
- [CanvasRenderingContext2D.createLinearGradient()](Web-API-CanvasRenderingContext2D-createLinearGradient--d994616bf7.md)
  - : Creates a linear gradient along the line given by the coordinates represented by the parameters.
- [CanvasRenderingContext2D.createRadialGradient()](Web-API-CanvasRenderingContext2D-createRadialGradient--2696e3ca81.md)
  - : Creates a radial gradient given by the coordinates of the two circles represented by the parameters.
- [CanvasRenderingContext2D.createPattern()](Web-API-CanvasRenderingContext2D-createPattern--71f1de913d.md)
  - : Creates a pattern using the specified image. It repeats the source in the directions specified by the repetition argument. This method returns a [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern).

### Shadows

- [CanvasRenderingContext2D.shadowBlur](Web-API-CanvasRenderingContext2D-shadowBlur--b772634d32.md)
  - : Specifies the blurring effect. Default: `0`.
- [CanvasRenderingContext2D.shadowColor](Web-API-CanvasRenderingContext2D-shadowColor--6f7f93c44a.md)
  - : Color of the shadow. Default: fully-transparent black.
- [CanvasRenderingContext2D.shadowOffsetX](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/shadowOffsetX)
  - : Horizontal distance the shadow will be offset. Default: `0`.
- [CanvasRenderingContext2D.shadowOffsetY](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/shadowOffsetY)
  - : Vertical distance the shadow will be offset. Default: `0`.

### Paths

The following methods can be used to manipulate paths of objects.

- [CanvasRenderingContext2D.beginPath()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/beginPath)
  - : Starts a new path by emptying the list of sub-paths. Call this method when you want to create a new path.
- [CanvasRenderingContext2D.closePath()](Web-API-CanvasRenderingContext2D-closePath--47f55892de.md)
  - : Causes the point of the pen to move back to the start of the current sub-path. It tries to draw a straight line from the current point to the start. If the shape has already been closed or has only one point, this function does nothing.
- [CanvasRenderingContext2D.moveTo()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/moveTo)
  - : Moves the starting point of a new sub-path to the (x, y) coordinates.
- [CanvasRenderingContext2D.lineTo()](Web-API-CanvasRenderingContext2D-lineTo--1bd6c2f990.md)
  - : Connects the last point in the current sub-path to the specified (x, y) coordinates with a straight line.
- [CanvasRenderingContext2D.bezierCurveTo()](Web-API-CanvasRenderingContext2D-bezierCurveTo--a1b23ed052.md)
  - : Adds a cubic Bézier curve to the current path.
- [CanvasRenderingContext2D.quadraticCurveTo()](Web-API-CanvasRenderingContext2D-quadraticCurveTo--b09380bd19.md)
  - : Adds a quadratic Bézier curve to the current path.
- [CanvasRenderingContext2D.arc()](Web-API-CanvasRenderingContext2D-arc--9841c31152.md)
  - : Adds a circular arc to the current path.
- [CanvasRenderingContext2D.arcTo()](Web-API-CanvasRenderingContext2D-arcTo--e92030bcae.md)
  - : Adds an arc to the current path with the given control points and radius, connected to the previous point by a straight line.
- [CanvasRenderingContext2D.ellipse()](Web-API-CanvasRenderingContext2D-ellipse--9c4716252e.md)
  - : Adds an elliptical arc to the current path.
- [CanvasRenderingContext2D.rect()](Web-API-CanvasRenderingContext2D-rect--ace2dff780.md)
  - : Creates a path for a rectangle at position (x, y) with a size that is determined by _width_ and _height_.
- [CanvasRenderingContext2D.roundRect()](Web-API-CanvasRenderingContext2D-roundRect--34f79958e6.md)
  - : Creates a path for a rectangle with rounded corners at position (x, y) with a size that is determined by _width_ and _height_ and radii determined by _radii_.

### Drawing paths

- [CanvasRenderingContext2D.fill()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fill)
  - : Fills the current sub-paths with the current fill style.
- [CanvasRenderingContext2D.stroke()](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md)
  - : Strokes the current sub-paths with the current stroke style.
- [CanvasRenderingContext2D.clip()](Web-API-CanvasRenderingContext2D-clip--6f7c35a696.md)
  - : Creates a clipping path from the current sub-paths. Everything drawn after `clip()` is called appears inside the clipping path only. For an example, see [Clipping paths](Web-API-Canvas_API-Tutorial-Compositing--5a983c2bfd.md) in the Canvas tutorial.
- [CanvasRenderingContext2D.isPointInPath()](Web-API-CanvasRenderingContext2D-isPointInPath--278efd6b8e.md)
  - : Reports whether or not the specified point is contained in the current path.
- [CanvasRenderingContext2D.isPointInStroke()](Web-API-CanvasRenderingContext2D-isPointInStroke--6c60d2a0d3.md)
  - : Reports whether or not the specified point is inside the area contained by the stroking of a path.

### Transformations

Objects in the `CanvasRenderingContext2D` rendering context have a current transformation matrix and methods to manipulate it. The transformation matrix is applied when creating the current default path, painting text, shapes and [Path2D](Web-API-Path2D--a278777724.md) objects. The methods listed below remain for historical and compatibility reasons as [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) objects are used in most parts of the API nowadays and will be used in the future instead.

- [CanvasRenderingContext2D.getTransform()](Web-API-CanvasRenderingContext2D-getTransform--700baaccca.md)
  - : Retrieves the current transformation matrix being applied to the context.
- [CanvasRenderingContext2D.rotate()](Web-API-CanvasRenderingContext2D-rotate--9b493b63c5.md)
  - : Adds a rotation to the transformation matrix. The angle argument represents a clockwise rotation angle and is expressed in radians.
- [CanvasRenderingContext2D.scale()](Web-API-CanvasRenderingContext2D-scale--a84722a47d.md)
  - : Adds a scaling transformation to the canvas units by x horizontally and by y vertically.
- [CanvasRenderingContext2D.translate()](Web-API-CanvasRenderingContext2D-translate--ed2cadd7a3.md)
  - : Adds a translation transformation by moving the canvas and its origin x horizontally and y vertically on the grid.
- [CanvasRenderingContext2D.transform()](Web-API-CanvasRenderingContext2D-transform--c7107b285a.md)
  - : Multiplies the current transformation matrix with the matrix described by its arguments.
- [CanvasRenderingContext2D.setTransform()](Web-API-CanvasRenderingContext2D-setTransform--c0db6b26a1.md)
  - : Resets the current transform to the identity matrix, and then invokes the `transform()` method with the same arguments.
- [CanvasRenderingContext2D.resetTransform()](Web-API-CanvasRenderingContext2D-resetTransform--4f03a2ac7f.md)
  - : Resets the current transform by the identity matrix.

### Compositing

- [CanvasRenderingContext2D.globalAlpha](Web-API-CanvasRenderingContext2D-globalAlpha--a383c48f43.md)
  - : Alpha value that is applied to shapes and images before they are composited onto the canvas. Default `1.0` (opaque).
- [CanvasRenderingContext2D.globalCompositeOperation](Web-API-CanvasRenderingContext2D-globalCompositeOperation--7d2ce41594.md)
  - : With `globalAlpha` applied this sets how shapes and images are drawn onto the existing bitmap.

### Drawing images

- [CanvasRenderingContext2D.drawImage()](Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md)
  - : Draws the specified image. This method is available in multiple formats, providing a great deal of flexibility in its use.

### Pixel manipulation

See also the [ImageData](Web-API-ImageData--97303801ed.md) object.

- [CanvasRenderingContext2D.createImageData()](Web-API-CanvasRenderingContext2D-createImageData--774cd94784.md)
  - : Creates a new, blank [ImageData](Web-API-ImageData--97303801ed.md) object with the specified dimensions. All of the pixels in the new object are transparent black.
- [CanvasRenderingContext2D.getImageData()](Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md)
  - : Returns an [ImageData](Web-API-ImageData--97303801ed.md) object representing the underlying pixel data for the area of the canvas denoted by the rectangle which starts at _(sx, sy)_ and has an _sw_ width and _sh_ height.
- [CanvasRenderingContext2D.putImageData()](Web-API-CanvasRenderingContext2D-putImageData--930e512156.md)
  - : Paints data from the given [ImageData](Web-API-ImageData--97303801ed.md) object onto the bitmap. If a dirty rectangle is provided, only the pixels from that rectangle are painted.

### Image smoothing

- [CanvasRenderingContext2D.imageSmoothingEnabled](Web-API-CanvasRenderingContext2D-imageSmoothingEnabled--bbc23120d7.md)
  - : Image smoothing mode; if disabled, images will not be smoothed if scaled.
- [CanvasRenderingContext2D.imageSmoothingQuality](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/imageSmoothingQuality)
  - : Allows you to set the quality of image smoothing.

### The canvas state

The `CanvasRenderingContext2D` rendering context contains a variety of drawing style states (attributes for line styles, fill styles, shadow styles, text styles). The following methods help you to work with that state:

- [CanvasRenderingContext2D.save()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/save)
  - : Saves the current drawing style state using a stack so you can revert any change you make to it using `restore()`.
- [CanvasRenderingContext2D.restore()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/restore)
  - : Restores the drawing style state to the last element on the 'state stack' saved by `save()`.
- [CanvasRenderingContext2D.canvas](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/canvas) *[read-only]*
  - : A reference to an `OffscreenCanvas` object.
- [CanvasRenderingContext2D.getContextAttributes()](Web-API-CanvasRenderingContext2D-getContextAttributes--c251607bef.md) *[experimental]*
  - : Returns an object containing the actual context attributes. Context attributes can be requested with [HTMLCanvasElement.getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md).
- [CanvasRenderingContext2D.reset()](Web-API-CanvasRenderingContext2D-reset--ab803781de.md)
  - : Resets the current drawing style state to the default values.

### Filters

- [CanvasRenderingContext2D.filter](Web-API-CanvasRenderingContext2D-filter--d232a5920a.md)
  - : Applies a CSS or SVG filter to the canvas; e.g., to change its brightness or blurriness.

## Unsupported properties and methods

The following method is **not supported** in the `OffscreenCanvasRenderingContext2D` interface:

- [CanvasRenderingContext2D.drawFocusIfNeeded()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawFocusIfNeeded)
  - : If a given element is focused, this method draws a focus ring around the current path.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvasRenderingContext2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/OffscreenCanvasRenderingContext2D)

## See also

- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
- [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md)
