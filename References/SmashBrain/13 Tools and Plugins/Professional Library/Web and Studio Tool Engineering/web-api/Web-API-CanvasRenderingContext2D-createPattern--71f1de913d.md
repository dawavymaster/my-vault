---
title: 'MDN — CanvasRenderingContext2D: createPattern() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createPattern
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 496de821dbeb5a9ef8b031992d8fa34fb3146fe2c70031e2254ad00063748afe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 263
---

# MDN — CanvasRenderingContext2D: createPattern() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: fillStyle property](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) · [CanvasRenderingContext2D: strokeStyle property](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLImageElement: complete property](Web-API-HTMLImageElement-complete--0df61d776f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createPattern) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createpattern/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createpattern/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.createPattern`

## Reference text

The **`CanvasRenderingContext2D.createPattern()`** method of the Canvas 2D API creates a pattern using the specified image and repetition.
This method returns a [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern).

This method doesn't draw anything to the canvas directly.
The pattern it creates must be assigned to the [CanvasRenderingContext2D.fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) or [CanvasRenderingContext2D.strokeStyle](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md) properties, after which it is applied to any subsequent drawing.

## Syntax

```js-nolint
createPattern(image, repetition)
```

### Parameters

- `image`
  - : An image to be used as the pattern's image.
    It can be any of the following:
    - [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) ([img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md))
    - [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement) ([image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md))
    - [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) ([video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md), by using the capture of the video)
    - [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) ([canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md))
    - [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
    - [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
    - [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)

- `repetition`
  - : A string indicating how to repeat the pattern's image.
    Possible values are:
    - `"repeat"` (both directions)
    - `"repeat-x"` (horizontal only)
    - `"repeat-y"` (vertical only)
    - `"no-repeat"` (neither direction)

    A [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) value is treated the same as the empty string (`""`): both are synonyms of `"repeat"`.

### Return value

An opaque [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern) describing a pattern.

If the `image` is not fully loaded ([HTMLImageElement.complete](Web-API-HTMLImageElement-complete--0df61d776f.md) is `false`), then [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) is returned.

## Examples

### Creating a pattern from an image

This example uses the `createPattern()` method to create a [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern) with a repeating source image.
Once created, the pattern is assigned to the canvas context's fill style and applied to a rectangle.

The original image looks like this:

[Source image: A flowery pattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createPattern/canvas_create_pattern.png)

#### HTML

```html
<canvas id="canvas" width="300" height="300"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const img = new Image();
img.src = "canvas_create_pattern.png";
// Only use the image after it's loaded
img.onload = () => {
  const pattern = ctx.createPattern(img, "repeat");
  ctx.fillStyle = pattern;
  ctx.fillRect(0, 0, 300, 300);
};
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createPattern)

### Creating a pattern from a canvas

In this example we create a pattern from the contents of an offscreen canvas.
We then apply it to the fill style of our primary canvas, and fill that canvas with the pattern.

#### JavaScript

```js
// Create a pattern, offscreen
const patternCanvas = document.createElement("canvas");
const patternContext = patternCanvas.getContext("2d");

// Give the pattern a width and height of 50
patternCanvas.width = 50;
patternCanvas.height = 50;

// Give the pattern a background color and draw an arc
patternContext.fillStyle = "#ffeecc";
patternContext.fillRect(0, 0, patternCanvas.width, patternCanvas.height);
patternContext.arc(0, 0, 50, 0, 0.5 * Math.PI);
patternContext.stroke();

// Create our primary canvas and fill it with the pattern
const canvas = document.createElement("canvas");
const ctx = canvas.getContext("2d");
const pattern = ctx.createPattern(patternCanvas, "repeat");
ctx.fillStyle = pattern;
ctx.fillRect(0, 0, canvas.width, canvas.height);

// Add our primary canvas to the webpage
document.body.appendChild(canvas);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createPattern)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createPattern)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createPattern)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasPattern](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern)
