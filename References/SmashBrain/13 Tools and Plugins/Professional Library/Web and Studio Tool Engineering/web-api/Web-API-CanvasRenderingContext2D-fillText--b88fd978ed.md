---
title: 'MDN — CanvasRenderingContext2D: fillText() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 553f133c8fc35b0551eacd451c04d4e4fdf6ced460eaba656b1785dc451fbff8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — CanvasRenderingContext2D: fillText() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: fillStyle property](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md) · [CanvasRenderingContext2D: stroke() method](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md) · [CanvasRenderingContext2D: strokeText() method](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md) · [CanvasRenderingContext2D: textAlign property](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md) · [CanvasRenderingContext2D: textBaseline property](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/filltext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/filltext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.CanvasRenderingContext2D.fillText`

## Reference text

The [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md) method
**`fillText()`**, part of the Canvas 2D API, draws a text string
at the specified coordinates, filling the string's characters with the current
[fillStyle](Web-API-CanvasRenderingContext2D-fillStyle--1f1bbcfaec.md). An optional parameter
allows specifying a maximum width for the rendered text, which the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) will achieve by condensing the text or by using a lower font size.

This method draws directly to the canvas without modifying the current path, so any
subsequent [fill()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fill) or
[stroke()](Web-API-CanvasRenderingContext2D-stroke--b659995ac2.md) calls will have no effect
on it.

The text is rendered using the font and text layout configuration as defined by the
[font](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/font),
[textAlign](Web-API-CanvasRenderingContext2D-textAlign--d13ecfbde3.md),
[textBaseline](Web-API-CanvasRenderingContext2D-textBaseline--83bdfb707b.md), and
[direction](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/direction) properties.

> [!NOTE]
> To draw the outlines of the characters in a string, call the context's
> [strokeText()](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md) method.

## Syntax

```js-nolint
fillText(text, x, y)
fillText(text, x, y, maxWidth)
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
  - : The x-axis coordinate of the point at which to begin drawing the text, in pixels.
- `y`
  - : The y-axis coordinate of the baseline on which to begin drawing the text, in pixels.
- `maxWidth` *[optional]*
  - : The maximum number of pixels wide the text may be once rendered. If not specified,
    there is no limit to the width of the text. However, if this value is provided, the
    user agent will adjust the kerning, select a more horizontally condensed font (if one
    is available or can be generated without loss of quality), or scale down to a smaller
    font size in order to fit the text in the specified width.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

### Drawing filled text

This example writes the words "Hello world" using the `fillText()` method.

#### HTML

First, we need a canvas to draw into. This code creates a context 400 pixels wide and
150 pixels across.

```html
<canvas id="canvas" width="400" height="150"></canvas>
```

#### JavaScript

The JavaScript code for this example follows.

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

ctx.font = "50px serif";
ctx.fillText("Hello world", 50, 90);
```

This code obtains a reference to the [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md), then gets a reference
to its 2D graphics context.

With that in hand, we set the [font](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/font) to
50-pixel-tall "serif" (the user's default [serif](https://en.wikipedia.org/wiki/Serif) font),
then call `fillText()` to draw the text "Hello world," starting at the
coordinates (50, 90).

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText)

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
ctx.fillText("Hello world", 50, 90, 140);
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/fillText)

## See also

- [Drawing text](Web-API-Canvas_API-Tutorial-Drawing_text--78ce47e210.md)
- [CanvasRenderingContext2D](Web-API-CanvasRenderingContext2D--5eedd329b2.md)
- [CanvasRenderingContext2D.strokeText()](Web-API-CanvasRenderingContext2D-strokeText--8d7da15295.md)
