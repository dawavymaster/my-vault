---
title: MDN — PaintWorkletGlobalScope
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f9e2b909e0a3a3dd1e549e19887c98fbb52d17e22b32d217537f3f06d99db23
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
upstream_status:
- experimental
---

# MDN — PaintWorkletGlobalScope

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) · [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md) · [Houdini APIs](Web-API-Houdini_APIs--160601f317.md) · [PaintWorkletGlobalScope: registerPaint() method](Web-API-PaintWorkletGlobalScope-registerPaint--7fabf4d66c.md) · [Worklet](Web-API-Worklet--769d95ef3b.md) · [`@supports` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paintworkletglobalscope/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/paintworkletglobalscope/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PaintWorkletGlobalScope`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope)

The **`PaintWorkletGlobalScope`** interface of the [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md) represents the global object available inside a paint [Worklet](Web-API-Worklet--769d95ef3b.md).

## Privacy concerns

To avoid leaking visited links, this feature is currently disabled in Chrome-based browsers for [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements with an `href` attribute, and for children of such elements. For details, see the following:

- The CSS Painting API [Privacy Considerations section](https://drafts.css-houdini.org/css-paint-api/#privacy-considerations)
- The CSS Painting API spec issue ["CSS Paint API leaks browsing history"](https://github.com/w3c/css-houdini-drafts/issues/791)

## Instance properties

_This interface inherits properties from [WorkletGlobalScope](https://developer.mozilla.org/en-US/docs/Web/API/WorkletGlobalScope)._

- [PaintWorkletGlobalScope.devicePixelRatio](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope/devicePixelRatio) *[read-only]* *[experimental]*
  - : Returns the current device's ratio of physical pixels to logical pixels.

## Instance methods

_This interface inherits methods from [WorkletGlobalScope](https://developer.mozilla.org/en-US/docs/Web/API/WorkletGlobalScope)._

- [PaintWorkletGlobalScope.registerPaint()](Web-API-PaintWorkletGlobalScope-registerPaint--7fabf4d66c.md) *[experimental]*
  - : Registers a class to programmatically generate an image where a CSS property expects a file.

## Examples

The following three examples go together to show creating, loading, and using a paint `Worklet`.

### Create a paint worklet

The following shows an example worklet module. This should be in a separate js file. Note that `registerPaint()` is called without a reference to a paint `Worklet`.

```js
class CheckerboardPainter {
  paint(ctx, geom, properties) {
    // The global object here is a PaintWorkletGlobalScope
    // Methods and properties can be accessed directly
    // as global features or prefixed using self
    const dpr = self.devicePixelRatio;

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

### Load a paint worklet

The following example demonstrates loading the above worklet from its js file and does so by feature detection.

```js
if ("paintWorklet" in CSS) {
  CSS.paintWorklet.addModule("checkerboard.js");
}
```

### Use a paint worklet

This example shows how to use a paint `Worklet` in a stylesheet, including the simplest way to provide a fallback if `CSS.paintWorklet` isn't supported.

```css
textarea {
  background-image: url("checkerboard.png"); /* Fallback */
  background-image: paint(checkerboard);
}
```

You can also use the [@supports](../web-css/Web-CSS-Reference-At-rules--supports--839e2c398e.md) at-rule.

```css
@supports (background: paint(id)) {
  textarea {
    background-image: paint(checkerboard);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PaintWorkletGlobalScope)

## See also

- [Using the CSS Painting API](Web-API-CSS_Painting_API-Guide--f54b6c1c01.md)
- [CSS Painting API](Web-API-CSS_Painting_API--b1974a3ce8.md)
- [Houdini APIs](Web-API-Houdini_APIs--160601f317.md)
