---
title: MDN — ResizeObserverEntry
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af0800b5c200a2c990c73ce8e08038aabdc22cdbea31f0c9b4c70fe918df7f5f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — ResizeObserverEntry

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) · [Element](Web-API-Element--269bf6482f.md) · [ResizeObserverEntry: borderBoxSize property](Web-API-ResizeObserverEntry-borderBoxSize--c5dddf6986.md) · [ResizeObserverEntry: contentBoxSize property](Web-API-ResizeObserverEntry-contentBoxSize--4988b42e3d.md) · [ResizeObserverEntry: contentRect property](Web-API-ResizeObserverEntry-contentRect--c18b5aec6d.md) · [ResizeObserverEntry: devicePixelContentBoxSize property](Web-API-ResizeObserverEntry-devicePixelContentBoxSize--6373cd9a73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/resizeobserverentry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ResizeObserverEntry`

## Reference text

The **`ResizeObserverEntry`** interface represents the object passed to the [ResizeObserver()](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserver/ResizeObserver) constructor's callback function, which allows you to access the new dimensions of the [Element](Web-API-Element--269bf6482f.md) or [SVGElement](Web-API-SVGElement--3f498e5b8b.md) being observed.

## Instance properties

- [ResizeObserverEntry.borderBoxSize](Web-API-ResizeObserverEntry-borderBoxSize--c5dddf6986.md) *[read-only]*
  - : An array of objects containing the new border box size of the observed element when the callback is run.
- [ResizeObserverEntry.contentBoxSize](Web-API-ResizeObserverEntry-contentBoxSize--4988b42e3d.md) *[read-only]*
  - : An array of objects containing the new content box size of the observed element when the callback is run.
- [ResizeObserverEntry.devicePixelContentBoxSize](Web-API-ResizeObserverEntry-devicePixelContentBoxSize--6373cd9a73.md) *[read-only]*
  - : An array of objects containing the new content box size in [device pixels](https://developer.mozilla.org/en-US/docs/Glossary/device%20pixel) of the observed element when the callback is run.
- [ResizeObserverEntry.contentRect](Web-API-ResizeObserverEntry-contentRect--c18b5aec6d.md) *[read-only]*
  - : A [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly) object containing the new size of the observed element when the callback is run. Note that this is now a legacy property that is retained in the spec for backward-compatibility reasons only.
- [ResizeObserverEntry.target](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry/target) *[read-only]*
  - : A reference to the [Element](Web-API-Element--269bf6482f.md) or [SVGElement](Web-API-SVGElement--3f498e5b8b.md) being observed.

> [!NOTE]
> The content box is the box in which content can be placed, meaning the border box minus the padding and border width. The border box encompasses the content, padding, and border. See [The box model](../learn_web_development/Learn_web_development-Core-Styling_basics-Box_model--f73d62ca1a.md) for further explanation.

## Instance methods

None.

## Examples

The following snippet is taken from the [resize-observer-text.html](https://mdn.github.io/dom-examples/resize-observer/resize-observer-text.html) ([see source](https://github.com/mdn/dom-examples/blob/main/resize-observer/resize-observer-text.html)) example.

Note that the code covers three different compatibility cases:

- Some old browsers may support `contentRect` but not `contentBoxSize`.
- Old versions of Firefox support `contentBoxSize`, but incorrectly implemented it as a single object rather than an array.
- Modern browsers support `contentBoxSize` as an array of objects, to enable them to report box sizes for fragmented elements (for example, in a multi-column scenario).

```js
const resizeObserver = new ResizeObserver((entries) => {
  for (const entry of entries) {
    if (entry.contentBoxSize) {
      // The standard makes contentBoxSize an array...
      if (entry.contentBoxSize[0]) {
        h1Elem.style.fontSize = `${Math.max(1.5, entry.contentBoxSize[0].inlineSize / 200)}rem`;
        pElem.style.fontSize = `${Math.max(1, entry.contentBoxSize[0].inlineSize / 600)}rem`;
      } else {
        // … but old versions of Firefox treat it as a single item
        h1Elem.style.fontSize = `${Math.max(1.5, entry.contentBoxSize.inlineSize / 200)}rem`;
        pElem.style.fontSize = `${Math.max(1, entry.contentBoxSize.inlineSize / 600)}rem`;
      }
    } else {
      h1Elem.style.fontSize = `${Math.max(1.5, entry.contentRect.width / 200)}rem`;
      pElem.style.fontSize = `${Math.max(1, entry.contentRect.width / 600)}rem`;
    }
  }
  console.log("Size changed");
});

resizeObserver.observe(divElem);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserverEntry)
