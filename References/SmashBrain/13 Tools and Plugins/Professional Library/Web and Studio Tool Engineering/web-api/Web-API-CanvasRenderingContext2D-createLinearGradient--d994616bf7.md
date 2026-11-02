---
title: 'MDN — CanvasRenderingContext2D: createLinearGradient() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createLinearGradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1eb93e6f98b3f02fa1e0368a0b8000f36ddd0734b1d788e7fcfc2b0b2a1f592
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — CanvasRenderingContext2D: createLinearGradient() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: createConicGradient() method](Web-API-CanvasRenderingContext2D-createConicGradient--44fa0e6878.md) · [CanvasRenderingContext2D: createRadialGradient() method](Web-API-CanvasRenderingContext2D-createRadialGradient--2696e3ca81.md) · [CanvasRenderingContext2D: fillStyle property](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) · [CanvasRenderingContext2D: strokeStyle property](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createLinearGradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createlineargradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createlineargradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.createLinearGradient`

## Reference text

The
**`CanvasRenderingContext2D.createLinearGradient()`**
method of the Canvas 2D API creates a gradient along the line connecting two given
coordinates.

[Source image: The gradient transitions colors along the gradient line, starting at point x0, y0 and going to x1, y1, even if those points extend the gradient line beyond the edges of the element on which the gradient is drawn.](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createLinearGradient/mdn-canvas-lineargradient.png)

This method returns a linear [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient). To be applied to a shape,
the gradient must first be assigned to the
[fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) or
[strokeStyle](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md) properties.

> [!NOTE]
> Gradient coordinates are global, i.e., relative to the current
> coordinate space. When applied to a shape, the coordinates are NOT relative to the
> shape's coordinates.

## Syntax

```js-nolint
createLinearGradient(x0, y0, x1, y1)
```

The `createLinearGradient()` method is specified by four parameters defining
the start and end points of the gradient line.

### Parameters

- `x0`
  - : The x-axis coordinate of the start point.
- `y0`
  - : The y-axis coordinate of the start point.
- `x1`
  - : The x-axis coordinate of the end point.
- `y1`
  - : The y-axis coordinate of the end point.

### Return value

A linear [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient) initialized with the specified line.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when non-finite values are passed as parameters.

## Examples

### Filling a rectangle with a linear gradient

This example initializes a linear gradient using the
`createLinearGradient()` method. Three color stops between the gradient's
start and end points are then created. Finally, the gradient is assigned to the canvas
context, and is rendered to a filled rectangle.

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

// Create a linear gradient
// The start gradient point is at x=20, y=0
// The end gradient point is at x=220, y=0
const gradient = ctx.createLinearGradient(20, 0, 220, 0);

// Add three color stops
gradient.addColorStop(0, "green");
gradient.addColorStop(0.5, "cyan");
gradient.addColorStop(1, "green");

// Set the fill style and draw a rectangle
ctx.fillStyle = gradient;
ctx.fillRect(20, 20, 200, 100);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createLinearGradient)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createLinearGradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createLinearGradient)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasRenderingContext2D.createRadialGradient()](Web-API-CanvasRenderingContext2D-createRadialGradient--2696e3ca81.md)
- [CanvasRenderingContext2D.createConicGradient()](Web-API-CanvasRenderingContext2D-createConicGradient--44fa0e6878.md)
