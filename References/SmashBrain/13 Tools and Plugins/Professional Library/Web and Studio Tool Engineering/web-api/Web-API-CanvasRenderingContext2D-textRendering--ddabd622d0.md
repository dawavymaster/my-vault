---
title: 'MDN — CanvasRenderingContext2D: textRendering property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/textRendering
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2d812ed9591ea015b17c493caf7310e51d8ced3908d7e1026c18a234933ff46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — CanvasRenderingContext2D: textRendering property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [`text-rendering` CSS property](../web-css/Web-CSS-Reference-Properties-text-rendering--4298df587c.md) · [text-rendering](../web-svg/Web-SVG-Reference-Attribute-text-rendering--f02552c883.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/textRendering) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/textrendering/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/canvasrenderingcontext2d/textrendering/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.CanvasRenderingContext2D.textRendering`

## Reference text

The **`CanvasRenderingContext2D.textRendering`** property of the [Canvas API](Web-API-Canvas_API--69725bfffc.md) provides information to the rendering engine about what to optimize for when rendering text.

The values correspond to the SVG [`text-rendering`](../web-svg/Web-SVG-Reference-Attribute-text-rendering--f02552c883.md) attribute (and CSS [text-rendering](../web-css/Web-CSS-Reference-Properties-text-rendering--4298df587c.md) property).

## Value

A text-rendering hint to the browser engine.
This one of:

- `auto`
  - : The browser makes educated guesses about when to optimize for speed, legibility, and geometric precision while drawing text.
- `optimizeSpeed`
  - : The browser emphasizes rendering speed over legibility and geometric precision when drawing text.
    It disables kerning and ligatures.
- `optimizeLegibility`
  - : The browser emphasizes legibility over rendering speed and geometric precision.
    This enables kerning and optional ligatures.
- `geometricPrecision`
  - : The browser emphasizes geometric precision over rendering speed and legibility.
    Certain aspects of fonts — such as kerning — don't scale linearly.
    For large scale factors, you might see less-than-beautiful text rendering, but the size is what you would expect (neither rounded up nor down to the nearest font size supported by the underlying operating system).

The property can be used to get or set the value.

## Examples

In this example we display the text "Hello World" using each of the supported values of the `textRendering` property.
The value is also displayed for each case by reading the property.

### HTML

```html
<canvas id="canvas" width="700" height="220"></canvas>
```

### JavaScript

```js
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");
ctx.font = "20px serif";

// Default (auto)
ctx.fillText(`Hello world (default: ${ctx.textRendering})`, 5, 20);

// Text rendering: optimizeSpeed
ctx.textRendering = "optimizeSpeed";
ctx.fillText(`Hello world (${ctx.textRendering})`, 5, 50);

// Text rendering: optimizeLegibility
ctx.textRendering = "optimizeLegibility";
ctx.fillText(`Hello world (${ctx.textRendering})`, 5, 80);

// Text rendering: geometricPrecision
ctx.textRendering = "geometricPrecision";
ctx.fillText(`Hello world (${ctx.textRendering})`, 5, 110);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/textRendering)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/textRendering)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/textRendering)
