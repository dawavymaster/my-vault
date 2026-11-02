---
title: 'MDN — CanvasRenderingContext2D: lineJoin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineJoin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 44896f6517c14e164b95e88e14ee0a7ac2369a6fe5c0fb19ea85ec583ad5639f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 287
---

# MDN — CanvasRenderingContext2D: lineJoin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: lineCap property](Web-API-CanvasRenderingContext2D-lineCap--ddc20280bd.md) · [CanvasRenderingContext2D: stroke() method](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md) · [CanvasRenderingContext2D: strokeRect() method](Web-API-CanvasRenderingContext2D-strokeRect--7e3b2d5856.md) · [CanvasRenderingContext2D: strokeText() method](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md) · [Applying styles and colors](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineJoin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/linejoin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/linejoin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CanvasRenderingContext2D.lineJoin`

## Reference text

The
**`CanvasRenderingContext2D.lineJoin`**
property of the Canvas 2D API determines the shape used to join two line segments where
they meet.

This property has no effect wherever two connected segments have the same direction,
because no joining area will be added in this case. Degenerate segments with a length of
zero (i.e., with all endpoints and control points at the exact same position) are also
ignored.

> [!NOTE]
> Lines can be drawn with the
> [stroke()](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md),
> [strokeRect()](Web-API-CanvasRenderingContext2D-strokeRect--7e3b2d5856.md),
> and [strokeText()](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md) methods.

## Value

There are three possible values for this property: `"round"`, `"bevel"`, and `"miter"`. The default is `"miter"`.

[Source image: Three horizontal zigzag lines with round, bevel, and miter values, shown from top to bottom respectively.](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineJoin/canvas_linejoin.png)

- `"round"`
  - : Rounds off the corners of a shape by filling an additional sector of disc centered
    at the common endpoint of connected segments. The radius for these rounded corners is
    equal to the line width.
- `"bevel"`
  - : Fills an additional triangular area between the common endpoint of connected
    segments, and the separate outside rectangular corners of each segment.
- `"miter"`
  - : Connected segments are joined by extending their outside edges to connect at a
    single point, with the effect of filling an additional lozenge-shaped area. This
    setting is affected by the [miterLimit](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/miterLimit) property. Default value.

## Examples

### Changing the joins in a path

This example applies rounded line joins to a path.

#### HTML

```html
<canvas id="canvas"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

ctx.lineWidth = 20;
ctx.lineJoin = "round";
ctx.beginPath();
ctx.moveTo(20, 20);
ctx.lineTo(190, 100);
ctx.lineTo(280, 20);
ctx.lineTo(280, 150);
ctx.stroke();
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineJoin)

### Comparison of line joins

The example below draws three different paths, demonstrating each of the three
`lineJoin` options.

```html hidden
<canvas id="my-canvas" width="150" height="150"></canvas>
```

```js
const ctx = document.getElementById("my-canvas").getContext("2d");
ctx.lineWidth = 10;

["round", "bevel", "miter"].forEach((join, i) => {
  ctx.lineJoin = join;
  ctx.beginPath();
  ctx.moveTo(-5, 5 + i * 40);
  ctx.lineTo(35, 45 + i * 40);
  ctx.lineTo(75, 5 + i * 40);
  ctx.lineTo(115, 45 + i * 40);
  ctx.lineTo(155, 5 + i * 40);
  ctx.stroke();
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineJoin)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineJoin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineJoin)

### WebKit/Blink-specific notes

- In WebKit- and Blink-based Browsers, a non-standard and deprecated method
  `ctx.setLineJoin()` is implemented in addition to this property.

## See also

- The interface defining this property: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasRenderingContext2D.lineCap](Web-API-CanvasRenderingContext2D-lineCap--ddc20280bd.md)
- [CanvasRenderingContext2D.lineWidth](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/lineWidth)
- [Applying styles and color](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md)
