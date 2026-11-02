---
title: 'MDN — PaintWorkletGlobalScope: registerPaint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope/registerPaint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc700947a92b28c4bd86232daeed01119c98cbbf2079ecd1d8d241c99232490c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 180
upstream_status:
- experimental
---

# MDN — PaintWorkletGlobalScope: registerPaint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Houdini APIs](Web-API-Houdini_APIs--160601f317.md) · [PaintWorkletGlobalScope](Web-API-PaintWorkletGlobalScope--2cab821491.md) · [Worklet: addModule() method](Web-API-Worklet-addModule--9b2a77f100.md) · [`paint()` CSS function](../web-css/Web-CSS-Reference-Values-image-paint--806f96f3d8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope/registerPaint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paintworkletglobalscope/registerpaint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paintworkletglobalscope/registerpaint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PaintWorkletGlobalScope.registerPaint`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope/registerPaint)

The **`registerPaint()`** method of the
[PaintWorkletGlobalScope](Web-API-PaintWorkletGlobalScope--2cab821491.md) interface registers a class to programmatically generate an
image where a CSS property expects a file.

## Syntax

```js-nolint
registerPaint(name, classRef)
```

### Parameters

- `name`
  - : The name of the worklet class to register.
- `classRef`
  - : A reference to the class that implements the worklet.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown when one of the arguments is invalid or missing.
- `InvalidModificationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when a worklet already exists with the specified name.

## Examples

The following shows registering an example worklet module. This should be in a separate
js file. Note that `registerPaint()` is called without a reference to
`PaintWorkletGlobalScope`. The file itself is loaded
through `CSS.paintWorklet.addModule()` (documented here on the parent class
of PaintWorklet, at [Worklet.addModule()](Web-API-Worklet-addModule--9b2a77f100.md)).

```js
/* checkboardWorklet.js */

class CheckerboardPainter {
  paint(ctx, geom, properties) {
    // Use `ctx` as if it was a normal canvas
    const colors = ["red", "green", "blue"];
    const size = 32;
    for (let y = 0; y < geom.height / size; y++) {
      for (let x = 0; x < geom.width / size; x++) {
        const color = colors[(x + y) % colors.length];
        ctx.beginPath();
        ctx.fillStyle = color;
        ctx.rect(x * size, y * size, size, size);
        ctx.fill();
      }
    }
  }
}

// Register our class under a specific name
registerPaint("checkerboard", CheckerboardPainter);
```

The first step in using a paintworklet is defining the paint worklet using the
`registerPaint()` function, as done above. To use it, you register it with
the `CSS.paintWorklet.addModule()` method:

```js
CSS.paintWorklet.addModule("checkboardWorklet.js");
```

You can then use the [paint()](../web-css/Web-CSS-Reference-Values-image-paint--806f96f3d8.md) CSS function in your
CSS anywhere an [&lt;image&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/image) value is valid.

```css
li {
  background-image: paint(checkerboard);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope/registerPaint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope/registerPaint)

## See also

- [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md)
- [Houdini APIs](Web-API-Houdini_APIs--160601f317.md)
