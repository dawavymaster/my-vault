---
title: 'MDN — ResizeObserverEntry: borderBoxSize property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/borderBoxSize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ee0e352318dd35f35a61fb5939dcde0272889c638618d43b8d228846450e01b4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 172
---

# MDN — ResizeObserverEntry: borderBoxSize property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md) · [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) · [`writing-mode` CSS property](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/borderBoxSize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/borderboxsize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/borderboxsize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ResizeObserverEntry.borderBoxSize`

## Reference text

The **`borderBoxSize`** read-only property of
the [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) interface returns an array containing the new
border box size of the observed element when the callback is run.

## Value

An array containing objects with the new border box size of the observed element. The
array is necessary to support elements that have multiple fragments, which occur in
multi-column scenarios. Each object in the array contains two properties:

- `blockSize`
  - : The length of the observed element's border box in the block dimension. For boxes
    with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the vertical dimension, or
    height; if the writing-mode is vertical, this is the horizontal dimension, or width.
- `inlineSize`
  - : The length of the observed element's border box in the inline dimension. For boxes
    with a horizontal [writing-mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md), this is the horizontal dimension, or
    width; if the writing-mode is vertical, this is the vertical dimension, or height.

> [!NOTE]
> For more explanation of writing modes and block and inline
> dimensions, read [Handling different text directions](../learn_web_development/Learn_web_development-Core-Styling_basics-Handling_different_text--9acfe4775f.md).

## Examples

```js
const resizeObserver = new ResizeObserver((entries) => {
  const calcBorderRadius = (size1, size2) =>
    `${Math.min(100, size1 / 10 + size2 / 10)}px`;

  for (const entry of entries) {
    if (entry.borderBoxSize?.length > 0) {
      entry.target.style.borderRadius = calcBorderRadius(
        entry.borderBoxSize[0].inlineSize,
        entry.borderBoxSize[0].blockSize,
      );
    } else {
      entry.target.style.borderRadius = calcBorderRadius(
        entry.contentRect.width,
        entry.contentRect.height,
      );
    }
  }
});

resizeObserver.observe(document.querySelector("div"));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/borderBoxSize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/borderBoxSize)
