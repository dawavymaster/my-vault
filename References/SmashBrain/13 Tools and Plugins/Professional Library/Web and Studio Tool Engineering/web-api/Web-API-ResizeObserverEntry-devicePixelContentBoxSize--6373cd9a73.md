---
title: 'MDN — ResizeObserverEntry: devicePixelContentBoxSize property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/devicePixelContentBoxSize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: beb94ee152f3564f47a87c62cffb0ddb7f59fa8cd02fe5c77ded82dae6ef34f8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 232
---

# MDN — ResizeObserverEntry: devicePixelContentBoxSize property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md) · [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) · [`writing-mode` CSS property](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/devicePixelContentBoxSize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/devicepixelcontentboxsize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/devicepixelcontentboxsize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ResizeObserverEntry.devicePixelContentBoxSize`

## Reference text

The **`devicePixelContentBoxSize`** read-only property of
the [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) interface returns an array containing the size in device pixels of the observed element when the callback is run.

## Value

An array containing objects with the new size of the observed element in device pixels. The
array is necessary to support elements that have multiple fragments, which occur in
multi-column scenarios. Each object in the array contains two properties:

- `blockSize`
  - : The size of the content-box, in device pixels, of the block dimension of the observed element. For boxes
    with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the vertical dimension, or
    height; if the writing-mode is vertical, this is the horizontal dimension, or width.
- `inlineSize`
  - : The size of the content box, in device pixels, of the inline direction of the observed element. For boxes
    with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the horizontal dimension, or
    width; if the writing-mode is vertical, this is the vertical dimension, or height.

> [!NOTE]
> For more information about writing modes and block and inline
> dimensions, read [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md).

## Examples

The following example is taken from the article [Pixel-perfect rendering with devicePixelContentBox](https://web.dev/articles/device-pixel-content-box). As the callback function of a [ResizeObserver](Web-API-ResizeObserver--bbfb4d5ba3.md)
is called after layout but before paint.
This provides an opportunity to log the exact size in physical pixels to
ensure a one-to-one mapping of canvas pixels to physical pixels.

```js
const observer = new ResizeObserver((entries) => {
  const entry = entries.find((entry) => entry.target === canvas);
  canvas.width = entry.devicePixelContentBoxSize[0].inlineSize;
  canvas.height = entry.devicePixelContentBoxSize[0].blockSize;

  /* … render to canvas … */
});
observer.observe(canvas, { box: "device-pixel-content-box" });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/devicePixelContentBoxSize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/devicePixelContentBoxSize)
