---
title: 'MDN — ResizeObserverEntry: contentBoxSize property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentBoxSize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 31675249f9c36123b0758c2c0ad8b4ea8a1c1207cb4c79b13b5ce600962e3f32
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
---

# MDN — ResizeObserverEntry: contentBoxSize property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) · [`border-radius` CSS property](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`writing-mode` CSS property](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentBoxSize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/contentboxsize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/contentboxsize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ResizeObserverEntry.contentBoxSize`

## Reference text

The **`contentBoxSize`** read-only property of
the [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) interface returns an array containing the new
content box size of the observed element when the callback is run.

## Value

An array containing objects with the new content box size of the observed element.
The array is necessary to support elements that have multiple fragments, which occur in multi-column scenarios. Each object in the array contains two properties:

- `blockSize`
  - : The length of the observed element's content box in the block dimension. For boxes
    with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the vertical dimension, or
    height; if the writing-mode is vertical, this is the horizontal dimension, or width.
- `inlineSize`
  - : The length of the observed element's content box in the inline dimension. For boxes
    with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the horizontal dimension, or
    width; if the writing-mode is vertical, this is the vertical dimension, or height.

> [!NOTE]
> For more explanation of writing modes and block and inline
> dimensions, read [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md).

## Examples

The following snippet is taken from the [resize-observer-border-radius.html](https://mdn.github.io/dom-examples/resize-observer/resize-observer-border-radius.html)
([see source](https://github.com/mdn/dom-examples/blob/main/resize-observer/resize-observer-border-radius.html)) example. This example includes a green box, sized as a percentage of the
viewport size. When the viewport size is changed, the box's rounded corners change in
proportion to the size of the box. We could just implement this using
[border-radius](../web-css/Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) with a percentage, but that quickly leads to ugly-looking
elliptical corners; this solution gives you nice square corners that scale with the box
size.

```js
const resizeObserver = new ResizeObserver((entries) => {
  for (const entry of entries) {
    if (entry.contentBoxSize) {
      // The standard makes contentBoxSize an array...
      if (entry.contentBoxSize[0]) {
        entry.target.style.borderRadius = `${Math.min(
          100,
          entry.contentBoxSize[0].inlineSize / 10 +
            entry.contentBoxSize[0].blockSize / 10,
        )}px`;
      } else {
        // … but old versions of Firefox treat it as a single item
        entry.target.style.borderRadius = `${Math.min(
          100,
          entry.contentBoxSize.inlineSize / 10 +
            entry.contentBoxSize.blockSize / 10,
        )}px`;
      }
    } else {
      entry.target.style.borderRadius = `${Math.min(
        100,
        entry.contentRect.width / 10 + entry.contentRect.height / 10,
      )}px`;
    }
  }
});

resizeObserver.observe(document.querySelector("div"));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentBoxSize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentBoxSize)
