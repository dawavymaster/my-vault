---
title: 'MDN — ResizeObserverEntry: contentRect property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentRect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 40a1873ccc6947abb855138590cfda3072e985b4ba9c9a74dfb49d059bce46fd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — ResizeObserverEntry: contentRect property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element](Web-API-Element--269bf6482f.md) · [ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) · [ResizeObserverEntry: borderBoxSize property](Web-API-ResizeObserverEntry-borderBoxSize--c5dddf6986.md) · [ResizeObserverEntry: contentBoxSize property](Web-API-ResizeObserverEntry-contentBoxSize--4988b42e3d.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentRect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/contentrect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/contentrect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ResizeObserverEntry.contentRect`

## Reference text

The `contentRect` read-only property of the
[ResizeObserverEntry](Web-API-ResizeObserverEntry--9135278775.md) interface returns a [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly)
object containing the new size of the observed element when the callback is run. Note
that this is better supported than [ResizeObserverEntry.borderBoxSize](Web-API-ResizeObserverEntry-borderBoxSize--c5dddf6986.md) or
[ResizeObserverEntry.contentBoxSize](Web-API-ResizeObserverEntry-contentBoxSize--4988b42e3d.md), but it is left over from an earlier
implementation of the Resize Observer API, is still included in the spec for web compat
reasons, and may be deprecated in future versions.

## Value

A [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly) object containing the new size of the element
indicated by the [target](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/target) property.

If the `target` is an HTML [Element](Web-API-Element--269bf6482f.md), the returned
`contentRect` is the element's content box. If the `target` is an
[SVGElement](Web-API-SVGElement--3f498e5b8b.md), the returned `contentRect` is the SVG's bounding
box.

## Examples

The following snippet is taken from the [resize-observer-text.html](https://mdn.github.io/dom-examples/resize-observer/resize-observer-text.html)
([see source](https://github.com/mdn/dom-examples/blob/main/resize-observer/resize-observer-text.html)) example. This uses a simple feature detection test to see if the browser
supports the newer [ResizeObserverEntry.contentBoxSize](Web-API-ResizeObserverEntry-contentBoxSize--4988b42e3d.md) property — if so,
it uses that to get the sizing data it needs. If not, it uses `contentRect`.

```js
const resizeObserver = new ResizeObserver((entries) => {
  for (const entry of entries) {
    if (entry.contentBoxSize) {
      h1Elem.style.fontSize = `${Math.max(
        1.5,
        entry.contentBoxSize.inlineSize / 200,
      )}rem`;
      pElem.style.fontSize = `${Math.max(
        1,
        entry.contentBoxSize.inlineSize / 600,
      )}rem`;
    } else {
      h1Elem.style.fontSize = `${Math.max(
        1.5,
        entry.contentRect.width / 200,
      )}rem`;
      pElem.style.fontSize = `${Math.max(1, entry.contentRect.width / 600)}rem`;
    }
  }
});

resizeObserver.observe(divElem);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentRect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/contentRect)
