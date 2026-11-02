---
title: MDN — ResizeObserverSize
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverSize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92f0e0b33e6263a27b0ebda28bc513d29c05e18b4dc62013390bec7338dfcb1e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — ResizeObserverSize

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) · [ResizeObserverEntry: contentBoxSize property](Web-API-ResizeObserverEntry-contentBoxSize--4988b42e3d.md) · [Resize Observer API](Web-API-Resize_Observer_API--df43af0273.md) · [CSS multi-column layout](../web-css/Web-CSS-Guides-Multicol_layout--8f627d03da.md) · [`writing-mode` CSS property](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverSize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserversize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserversize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ResizeObserverSize`

## Reference text

The **`ResizeObserverSize`** interface of the [Resize Observer API](Web-API-Resize_Observer_API--df43af0273.md) is used by the [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) interface to access the box sizing properties of the element being observed.

> [!NOTE]
> In [multi-column layout](../web-css/Web-CSS-Guides-Multicol_layout--8f627d03da.md), which is a fragmented context, the sizing returned by `ResizeObserverSize` will be the size of the first column.

## Instance properties

- [ResizeObserverSize.blockSize](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverSize/blockSize) *[read-only]*
  - : The length of the observed element's border box in the block dimension. For boxes with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the vertical dimension, or height; if the writing-mode is vertical, this is the horizontal dimension, or width.
- [ResizeObserverSize.inlineSize](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverSize/inlineSize) *[read-only]*
  - : The length of the observed element's border box in the inline dimension. For boxes with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the horizontal dimension, or width; if the writing-mode is vertical, this is the vertical dimension, or height.

> [!NOTE]
> For more explanation of writing modes and block and inline dimensions, read [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md).

## Examples

In this example the [ResizeObserverEntry.contentBoxSize](Web-API-ResizeObserverEntry-contentBoxSize--4988b42e3d.md) property returns a `ResizeObserverSize` object. This is an array containing the sizing information for the content box of the observed element.

```js
const resizeObserver = new ResizeObserver((entries) => {
  for (const entry of entries) {
    console.log(entry.contentBoxSize[0]); // a ResizeObserverSize
  }
});

resizeObserver.observe(divElem);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverSize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverSize)
