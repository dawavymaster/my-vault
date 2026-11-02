---
title: 'MDN — Window: scrollY property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollY
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3e60b59cea4ff532668c8663f4cb6452b2e4ea1117d183cd8366e86e4b7da6ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — Window: scrollY property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Window](Web-API-Window--0813be973f.md) · [Window: scroll() method](Web-API-Window-scroll--a91fd37189.md) · [Window: scrollBy() method](Web-API-Window-scrollBy--370015cabe.md) · [Window: scrollX property](Web-API-Window-scrollX--0f6030106d.md) · [`overscroll-behavior` CSS property](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollY) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/scrolly/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/scrolly/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.scrollY`

## Reference text

The read-only **`scrollY`** property of the [Window](Web-API-Window--0813be973f.md) interface returns the number of pixels by which the document is currently scrolled vertically. This value is subpixel precise in modern browsers, meaning that it isn't necessarily a whole number. You can get the number of pixels the document is scrolled horizontally from the [scrollX](Web-API-Window-scrollX--0f6030106d.md) property.

## Value

A double-precision floating-point value indicating the number of pixels by which the document is currently scrolled vertically from the origin, where a positive value means the content is scrolled down (to reveal more content to the bottom). In more technical terms, `scrollY` returns the Y coordinate of the top edge of the current [viewport](../glossary/Glossary-Viewport--80a2af57d9.md). If the document isn't scrolled at all top or down, then `scrollY` is 0. If there is no viewport, the returned value is 0. If the document is rendered on a subpixel-precise device, then the returned value is also subpixel-precise and may contain a decimal component.

> [!NOTE]
> If you need an integer value, you can use [Math.round()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md) to round it off.

Safari responds to overscrolling by updating `scrollY` beyond the maximum scroll position (unless the default "bounce" effect is disabled, such as by setting [overscroll-behavior](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) to `none`), while Chrome and Firefox do not. For example, `scrollY` may be negative on Safari just by continuing to scroll up when the document is already at the top.

This property is read-only. To scroll the window to a particular place, use [Window.scroll()](Web-API-Window-scroll--a91fd37189.md).

## Examples

```js
// make sure and go down to the second page
if (window.scrollY) {
  window.scroll(0, 0); // reset the scroll position to the top left of the document.
}

window.scrollByPages(1);
```

## Notes

Use this property to check that the document hasn't already been scrolled when using
relative scroll functions such as [scrollBy()](Web-API-Window-scrollBy--370015cabe.md),
[scrollByLines()](https://developer.mozilla.org/en-US/docs/Web/API/window/scrollByLines), or
[scrollByPages()](https://developer.mozilla.org/en-US/docs/Web/API/window/scrollByPages).

The `pageYOffset` property is an alias for the `scrollY` property. This means if you haven't re-assigned either property, `window.pageYOffset === window.scrollY` is always true.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollY)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollY)

## See also

- [window.scrollX](Web-API-Window-scrollX--0f6030106d.md)
