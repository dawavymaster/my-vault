---
title: 'MDN — CanvasRenderingContext2D: createConicGradient() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createConicGradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 541af3aabe2d49597b20142f000aaef661def4f0ffccd2b3bd582f30e098e37f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
---

# MDN — CanvasRenderingContext2D: createConicGradient() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: createLinearGradient() method](Web-API-CanvasRenderingContext2D-createLinearGradient--d994616bf7.md) · [CanvasRenderingContext2D: createRadialGradient() method](Web-API-CanvasRenderingContext2D-createRadialGradient--2696e3ca81.md) · [CanvasRenderingContext2D: fillStyle property](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) · [CanvasRenderingContext2D: strokeStyle property](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createConicGradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createconicgradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/createconicgradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.createConicGradient`

## Reference text

The **`CanvasRenderingContext2D.createConicGradient()`** method of the Canvas 2D API creates a gradient around a point with given coordinates.

This method returns a conic [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient). To be applied to a shape, the gradient must first be assigned to the [fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) or [strokeStyle](Web-API-CanvasRenderingContext2D-strokeStyle--7901c06680.md) properties.

> [!NOTE]
> Gradient coordinates are global, i.e., relative to the current coordinate space. When applied to a shape, the coordinates are NOT relative to the shape's coordinates.

## Syntax

```js-nolint
createConicGradient(startAngle, x, y)
```

### Parameters

- `startAngle`
  - : The angle at which to begin the gradient, in radians. The angle starts from a line going horizontally right from the center, and proceeds clockwise.
- `x`
  - : The x-axis coordinate of the center of the gradient.
- `y`
  - : The y-axis coordinate of the center of the gradient.

### Return value

A conic [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient).

## Examples

### Filling a rectangle with a conic gradient

This example initializes a conic gradient using the `createConicGradient()` method. Five color stops between around the center coordinate are then created. Finally, the gradient is assigned to the canvas context, and is rendered to a filled rectangle.

#### HTML

```html
<canvas id="canvas" width="240" height="240"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

// Create a conic gradient
// The start angle is 0
// The center position is 100, 100
const gradient = ctx.createConicGradient(0, 100, 100);

// Add five color stops
gradient.addColorStop(0, "red");
gradient.addColorStop(0.25, "orange");
gradient.addColorStop(0.5, "yellow");
gradient.addColorStop(0.75, "green");
gradient.addColorStop(1, "blue");

// Set the fill style and draw a rectangle
ctx.fillStyle = gradient;
ctx.fillRect(20, 20, 200, 200);
```

#### Rectangle result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createConicGradient)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createConicGradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/createConicGradient)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasGradient](https://developer.mozilla.org/en-US/docs/Web/API/CanvasGradient)
- [CanvasRenderingContext2D.createLinearGradient()](Web-API-CanvasRenderingContext2D-createLinearGradient--d994616bf7.md)
- [CanvasRenderingContext2D.createRadialGradient()](Web-API-CanvasRenderingContext2D-createRadialGradient--2696e3ca81.md)
