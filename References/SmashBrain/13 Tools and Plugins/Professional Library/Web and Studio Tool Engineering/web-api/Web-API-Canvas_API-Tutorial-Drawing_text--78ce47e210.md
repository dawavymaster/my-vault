---
title: MDN — Drawing text
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f399795f0cbbf89bf9737235a7964de7d51369ce725dac2ab014fede3f1dabda
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 449
---

# MDN — Drawing text

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: fillText() method](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md) · [CanvasRenderingContext2D: strokeText() method](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md) · [CanvasRenderingContext2D: textAlign property](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md) · [CanvasRenderingContext2D: textBaseline property](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) · [Applying styles and colors](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md) · [TextMetrics](Web-API-TextMetrics--17c197bd54.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/drawing_text/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvas_api/tutorial/drawing_text/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Canvas API](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text) [MDN PreviousNext — Web/API/Canvas_API/Tutorial/Applying_styles_and_colors](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text)

After having seen how to [apply styles and colors](Web-API-Canvas_API-Tutorial-Applying_styles_and_colors--05746c1d8a.md) in the previous chapter, we will now have a look at how to draw text onto the canvas.

## Drawing text

The canvas rendering context provides two methods to render text:

- [fillText(text, x, y \[, maxWidth\])](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md)
  - : Fills a given text at the given (x,y) position. Optionally with a maximum width to draw.
- [strokeText(text, x, y \[, maxWidth\])](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md)
  - : Strokes a given text at the given (x,y) position. Optionally with a maximum width to draw.

### A `fillText` example

The text is filled using the current `fillStyle`.

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");
  ctx.font = "48px serif";
  ctx.fillText("Hello world", 10, 50);
}
```

```html hidden
<canvas id="my-canvas" width="300" height="100"></canvas>
```

```js hidden
draw();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text)

### A `strokeText` example

The text is filled using the current `strokeStyle`.

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");
  ctx.font = "48px serif";
  ctx.strokeText("Hello world", 10, 50);
}
```

```html hidden
<canvas id="my-canvas" width="300" height="100"></canvas>
```

```js hidden
draw();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text)

## Styling text

In the examples above we are already making use of the `font` property to make the text a bit larger than the default size. There are some more properties which let you adjust the way the text gets displayed on the canvas:

- [font = value](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/font)
  - : The current text style being used when drawing text. This string uses the same syntax as the [CSS](../web-css/Web-CSS--2f6ea8623d.md) [font](../web-css/Web-CSS-Reference-Properties-font--e07e78ca0d.md) property. The default font is 10px sans-serif.
- [textAlign = value](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md)
  - : Text alignment setting. Possible values: `start`, `end`, `left`, `right` or `center`. The default value is `start`.
- [textBaseline = value](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md)
  - : Baseline alignment setting. Possible values: `top`, `hanging`, `middle`, `alphabetic`, `ideographic`, `bottom`. The default value is `alphabetic`.
- [direction = value](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/direction)
  - : Directionality. Possible values: `ltr`, `rtl`, `inherit`. The default value is `inherit`.

These properties might be familiar to you, if you have worked with CSS before.

The following diagram from the [HTML spec](https://html.spec.whatwg.org/multipage/canvas.html#text-styles) demonstrates the various baselines supported by the `textBaseline` property.

[Source image: The em-over baseline is roughly at the top of the glyphs in a font, the hanging baseline is where some glyphs like आ are anchored, the middle is half-way between the em-over and em-under baselines, the alphabetic baseline is where characters like Á, ÿ, f, and Ω are anchored, the ideographic-under baseline is where glyphs like 私 and 達 are anchored, and the em-under baseline is roughly at the bottom of the glyphs in a font. The top and bottom of the bounding box can be far from these baselines, due to glyphs extending far outside em-over and em-under baselines.](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text/baselines.png)

### A `textBaseline` example

This example demonstrates the various `textBaseline` property values.
See the [`CanvasRenderingContext2D.textBaseline`](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) page for more information and detailed examples.

```html hidden live-sample___textBaseline
<canvas id="my-canvas" width="400" height="100"></canvas>
```

```js live-sample___textBaseline
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");
  ctx.font = "48px serif";

  ctx.textBaseline = "hanging";
  ctx.strokeText("hanging", 10, 50);

  ctx.textBaseline = "middle";
  ctx.strokeText("middle", 250, 50);

  ctx.beginPath();
  ctx.moveTo(10, 50);
  ctx.lineTo(300, 50);
  ctx.stroke();
}
```

```js hidden live-sample___textBaseline
draw();
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text)

## Advanced text measurements

In the case you need to obtain more details about the text, the following method allows you to measure it.

- [measureText()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/measureText)
  - : Returns a [TextMetrics](Web-API-TextMetrics--17c197bd54.md) object containing the width, in pixels, that the specified text will be when drawn in the current text style.

The following code snippet shows how you can measure a text and get its width.

```js
function draw() {
  const ctx = document.getElementById("my-canvas").getContext("2d");
  const text = ctx.measureText("foo"); // TextMetrics object
  text.width; // 16;
}
```

[MDN PreviousNext — Web/API/Canvas_API/Tutorial/Applying_styles_and_colors](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API/Tutorial/Drawing_text)
