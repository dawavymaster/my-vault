---
title: 'MDN — CanvasRenderingContext2D: scale() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/scale
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55719978013d2c6d263bdb54fa4f46867a437c4e39f0c076a349bf31ebd789e6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — CanvasRenderingContext2D: scale() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: fillText() method](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/scale) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/scale/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/scale/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.scale`

## Reference text

The
**`CanvasRenderingContext2D.scale()`**
method of the Canvas 2D API adds a scaling transformation to the canvas units
horizontally and/or vertically.

By default, one unit on the canvas is exactly one pixel. A scaling transformation
modifies this behavior. For instance, a scaling factor of 0.5 results in a unit size of
0.5 pixels; shapes are thus drawn at half the normal size. Similarly, a scaling factor
of 2.0 increases the unit size so that one unit becomes two pixels; shapes are thus
drawn at twice the normal size.

## Syntax

```js-nolint
scale(x, y)
```

### Parameters

- `x`
  - : Scaling factor in the horizontal direction. A negative value flips pixels across the
    vertical axis. A value of `1` results in no horizontal scaling.
- `y`
  - : Scaling factor in the vertical direction. A negative value flips pixels across the
    horizontal axis. A value of `1` results in no vertical scaling.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Scaling a shape

This example draws a scaled rectangle. A non-scaled rectangle is then drawn for
comparison.

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

The rectangle has a specified width of 8 and a height of 20. The transformation matrix
scales it by 9x horizontally and by 3x vertically. Thus, its final size is a width of 72
and a height of 60.

Notice that its position on the canvas also changes. Since its specified corner is (10,
10\), its rendered corner becomes (90, 30).

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

// Scaled rectangle
ctx.scale(9, 3);
ctx.fillStyle = "red";
ctx.fillRect(10, 10, 8, 20);

// Reset current transformation matrix to the identity matrix
ctx.setTransform(1, 0, 0, 1, 0, 0);

// Non-scaled rectangle
ctx.fillStyle = "gray";
ctx.fillRect(10, 10, 8, 20);
```

#### Result

The scaled rectangle is red, and the non-scaled rectangle is gray.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/scale)

### Flipping things horizontally or vertically

You can use `scale(-1, 1)` to flip the context horizontally and
`scale(1, -1)` to flip it vertically. In this example, the words "Hello
world!" are flipped horizontally.

Note that the call to [fillText()](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md)
specifies a negative x coordinate. This is to adjust for the negative scaling factor:
`-280 * -1` becomes `280`, and text is drawn leftwards from that
point.

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

ctx.scale(-1, 1);
ctx.font = "48px serif";
ctx.fillText("Hello world!", -280, 90);
ctx.setTransform(1, 0, 0, 1, 0, 0);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/scale)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/scale)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/scale)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
