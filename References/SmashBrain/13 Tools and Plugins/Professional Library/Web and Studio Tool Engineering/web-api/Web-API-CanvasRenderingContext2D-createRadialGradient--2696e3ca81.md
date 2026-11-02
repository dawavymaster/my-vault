---
title: 'MDN — CanvasRenderingContext2D: createRadialGradient() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createRadialGradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8ac067ddd9d9b94e4e78a2cadd75aaf8d2e6ad8f99d5351a9d988ffbdfaa0c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 244
---

# MDN — CanvasRenderingContext2D: createRadialGradient() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: createConicGradient() method](Web-API-CanvasRenderingContext2D-createConicGradient--44fa0e6878.md) · [CanvasRenderingContext2D: createLinearGradient() method](Web-API-CanvasRenderingContext2D-createLinearGradient--d994616bf7.md) · [CanvasRenderingContext2D: fillStyle property](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) · [CanvasRenderingContext2D: strokeStyle property](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createRadialGradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createradialgradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createradialgradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.createRadialGradient`

## Reference text

The
**`CanvasRenderingContext2D.createRadialGradient()`**
method of the Canvas 2D API creates a radial gradient using the size and coordinates of
two circles.

This method returns a [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient). To be applied to a shape, the
gradient must first be assigned to the [fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) or [strokeStyle](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md) properties.

> [!NOTE]
> Gradient coordinates are global, i.e., relative to the current
> coordinate space. When applied to a shape, the coordinates are NOT relative to the
> shape's coordinates.

## Syntax

```js-nolint
createRadialGradient(x0, y0, r0, x1, y1, r1)
```

The `createRadialGradient()` method is specified by six parameters, three
defining the gradient's start circle, and three defining the end circle.

### Parameters

- `x0`
  - : The x-axis coordinate of the start circle.
- `y0`
  - : The y-axis coordinate of the start circle.
- `r0`
  - : The radius of the start circle. Must be non-negative and finite.
- `x1`
  - : The x-axis coordinate of the end circle.
- `y1`
  - : The y-axis coordinate of the end circle.
- `r1`
  - : The radius of the end circle. Must be non-negative and finite.

### Return value

A radial [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient) initialized with the two specified circles.

### Exceptions

- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when non-finite values are passed in parameter.
- `IndexSizeError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when a negative radius is passed in parameter.

## Examples

### Filling a rectangle with a radial gradient

This example initializes a radial gradient using the
`createRadialGradient()` method. Three color stops between the gradient's two
circles are then created. Finally, the gradient is assigned to the canvas context, and
is rendered to a filled rectangle.

#### HTML

```html
<canvas id="canvas" width="200" height="200"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

// Create a radial gradient
// The inner circle is at x=110, y=90, with radius=30
// The outer circle is at x=100, y=100, with radius=70
const gradient = ctx.createRadialGradient(110, 90, 30, 100, 100, 70);

// Add three color stops
gradient.addColorStop(0, "pink");
gradient.addColorStop(0.9, "white");
gradient.addColorStop(1, "green");

// Set the fill style and draw a rectangle
ctx.fillStyle = gradient;
ctx.fillRect(20, 20, 160, 160);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createRadialGradient)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createRadialGradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createRadialGradient)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasRenderingContext2D.createLinearGradient()](Web-API-CanvasRenderingContext2D-createLinearGradient--d994616bf7.md)
- [CanvasRenderingContext2D.createConicGradient()](Web-API-CanvasRenderingContext2D-createConicGradient--44fa0e6878.md)
