---
title: 'MDN — CanvasRenderingContext2D: roundRect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/roundRect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e8327bc355907407cd86c8f7e06044a79cdddaa88170a8f0686bd13c12837382
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 511
---

# MDN — CanvasRenderingContext2D: roundRect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: fillRect() method](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md) · [CanvasRenderingContext2D: rect() method](Web-API-CanvasRenderingContext2D-rect--ace2dff780.md) · [CanvasRenderingContext2D: stroke() method](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md) · [CanvasRenderingContext2D: strokeRect() method](Web-API-CanvasRenderingContext2D-strokeRect--7e3b2d5856.md) · [DOMPoint](Web-API-DOMPoint--d32220380e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/roundRect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/roundrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/roundrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.roundRect`

## Reference text

The **`CanvasRenderingContext2D.roundRect()`** method of the Canvas 2D API adds a rounded rectangle to the current path.

The radii of the corners can be specified in much the same way as the CSS [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) property.

Like other methods that modify the current path, this method does not directly render anything.
To draw the rounded rectangle onto a canvas, you can use the [fill()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fill) or [stroke()](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md) methods.

## Syntax

```js-nolint
roundRect(x, y, width, height, radii)
```

### Parameters

- `x`
  - : The x-axis coordinate of the rectangle's starting point, in pixels.
- `y`
  - : The y-axis coordinate of the rectangle's starting point, in pixels.
- `width`
  - : The rectangle's width. Positive values are to the right, and negative to the left.
- `height`
  - : The rectangle's height. Positive values are down, and negative are up.
- `radii`
  - : A number or list specifying the radii of the circular arc to be used for the corners of the rectangle.
    The number and order of the radii function in the same way as the [border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) CSS property when `width` and `height` are _positive_:
    - `all-corners`
    - `[all-corners]`
    - `[top-left-and-bottom-right, top-right-and-bottom-left]`
    - `[top-left, top-right-and-bottom-left, bottom-right]`
    - `[top-left, top-right, bottom-right, bottom-left]`

    If `width` is _negative_ the rounded rectangle is flipped horizontally, so the radius values that normally apply to the left corners are used on the right and vice versa.
    Similarly, when `height` is negative, the rounded rect is flipped vertically.
    The specified radii may be scaled (reduced) if any of the edges are shorter than the combined radius of the vertices on either end.

    The `radii` parameter can also be a [DOMPoint](Web-API-DOMPoint--d32220380e.md) or [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) instance, or an object containing the same properties (`{x: 0, y: 0}`), or a list of such objects, or a list mixing numbers and such objects.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : If `radii` is a list that has zero or more than four elements, or if one of its values is a negative number.

## Examples

### Drawing rectangles

This example creates a number of rounded rectangular paths using the `roundRect()` method.
The paths are then rendered using the `stroke()` method.

#### HTML

```html
<canvas id="canvas" width="700" height="300"></canvas>
```

#### JavaScript

First we create a context for drawing our rounded rectangles.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
```

The code below draws two rectangles, both starting from the point (10, 20) and with a width of 150 and a height of 100.
The first rectangle is drawn in red and specifies a zero radius for all the corners using a number as an argument.
The second is drawn in blue, and specifies a 40px radius as a single element in a list.

```js
// Rounded rectangle with zero radius (specified as a number)
ctx.strokeStyle = "red";
ctx.beginPath();
ctx.roundRect(10, 20, 150, 100, 0);
ctx.stroke();

// Rounded rectangle with 40px radius (single element list)
ctx.strokeStyle = "blue";
ctx.beginPath();
ctx.roundRect(10, 20, 150, 100, [40]);
ctx.stroke();
```

Below the previous rectangle we draw another in orange that specifies the values of the radii of opposite corners.

```js
// Rounded rectangle with 2 different radii
ctx.strokeStyle = "orange";
ctx.beginPath();
ctx.roundRect(10, 150, 150, 100, [10, 40]);
ctx.stroke();
```

Finally, we draw two rounded rectangles that have four values for the radii and the same starting point.
The difference here is that the second is drawn with a negative width.

```js
// Rounded rectangle with four different radii
ctx.strokeStyle = "green";
ctx.beginPath();
ctx.roundRect(400, 20, 200, 100, [0, 30, 50, 60]);
ctx.stroke();

// Same rectangle drawn backwards
ctx.strokeStyle = "magenta";
ctx.beginPath();
ctx.roundRect(400, 150, -200, 100, [0, 30, 50, 60]);
ctx.stroke();
```

#### Result

The result is shown below.
For the two rectangles on the right, note how the bottom rectangle is drawn with a negative width, and how this flips the rectangle horizontally.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/roundRect)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/roundRect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/roundRect)

## See also

- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasRenderingContext2D.rect()](Web-API-CanvasRenderingContext2D-rect--ace2dff780.md)
- [CanvasRenderingContext2D.fillRect](Web-API-CanvasRenderingContext2D-fillRect--00c2f9dd33.md)
- [CanvasRenderingContext2D.strokeRect()](Web-API-CanvasRenderingContext2D-strokeRect--7e3b2d5856.md)
- [CanvasRenderingContext2D.fill()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fill)
- [CanvasRenderingContext2D.stroke()](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md)
