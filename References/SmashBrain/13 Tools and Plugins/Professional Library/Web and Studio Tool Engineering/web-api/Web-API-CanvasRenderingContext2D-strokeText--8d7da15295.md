---
title: 'MDN — CanvasRenderingContext2D: strokeText() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/strokeText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 572bfce0a98daee131593d7ed6649162b44bac0700de392bf3bae9e3a6a24e97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 355
---

# MDN — CanvasRenderingContext2D: strokeText() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: fillText() method](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md) · [CanvasRenderingContext2D: stroke() method](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md) · [CanvasRenderingContext2D: textAlign property](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md) · [CanvasRenderingContext2D: textBaseline property](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md) · [Drawing text](Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/strokeText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/stroketext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/stroketext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.strokeText`

## Reference text

The [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) method
**`strokeText()`**, part of the Canvas 2D API, strokes — that
is, draws the outlines of — the characters of a text string at the specified
coordinates. An optional parameter allows specifying a maximum width for the rendered
text, which the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) will achieve by condensing the text or by
using a lower font size.

This method draws directly to the canvas without modifying the current path, so any
subsequent [fill()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fill) or
[stroke()](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md) calls will have no effect
on it.

> [!NOTE]
> Use the [fillText()](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md) method to
> fill the text characters rather than having just their outlines drawn.

## Syntax

```js-nolint
strokeText(text, x, y)
strokeText(text, x, y, maxWidth)
```

### Parameters

- `text`
  - : A string specifying the text string to render into the context.
    The text is rendered using the settings specified by
    [font](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/font),
    [textAlign](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md),
    [textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md), and
    [direction](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/direction).
- `x`
  - : The x-axis coordinate of the point at which to begin drawing the text.
- `y`
  - : The y-axis coordinate of the point at which to begin drawing the text.
- `maxWidth` *[optional]*
  - : The maximum width the text may be once rendered. If not specified, there is no limit
    to the width of the text. However, if this value is provided, the user agent will
    adjust the kerning, select a more horizontally condensed font (if one is available or
    can be generated without loss of quality), or scale down to a smaller font size in
    order to fit the text in the specified width.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Drawing text outlines

This example writes the words "Hello world" using the `strokeText()` method.

#### HTML

First, we need a canvas to draw into. This code creates a context 400 pixels wide and
150 pixels high.

```html
<canvas id="canvas" width="400" height="150"></canvas>
```

#### JavaScript

The JavaScript code for this example follows.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

ctx.font = "50px serif";
ctx.strokeText("Hello world", 50, 90);
```

This code obtains a reference to the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), then gets a reference
to its 2D graphics context.

With that in hand, we set the [font](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/font) to
50-pixel-tall "serif" (the user's default [serif](https://en.wikipedia.org/wiki/Serif) font),
then call `strokeText()` to draw the text "Hello world," starting at the
coordinates (50, 90).

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/strokeText)

### Restricting the text size

This example writes the words "Hello world," restricting its width to 140 pixels.

#### HTML

```html
<canvas id="canvas" width="400" height="150"></canvas>
```

#### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

ctx.font = "50px serif";
ctx.strokeText("Hello world", 50, 90, 140);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/strokeText)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/strokeText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/strokeText)

## See also

- [Drawing text](Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md)
- The interface defining this method: [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasRenderingContext2D.fillText()](Web-API-CanvasRenderingContext2D-fillText--b88fd978ed.md)
