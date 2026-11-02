---
title: 'MDN — Window: scrollX property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3bf36c17d574ab890666bd56cb4332025aa0d81fa7954a999cbbd03aecfb44d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 316
---

# MDN — Window: scrollX property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Window](Web-API-Window--0813be973f.md) · [Window: scroll() method](Web-API-Window-scroll--a91fd37189.md) · [Window: scrollY property](Web-API-Window-scrollY--5acf7278f3.md) · [`overscroll-behavior` CSS property](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) · [Math.round()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/scrollx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/scrollx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Window.scrollX`

## Reference text

The read-only **`scrollX`** property of the [Window](Web-API-Window--0813be973f.md) interface returns the number of pixels by which the document is currently scrolled horizontally. This value is subpixel precise in modern browsers, meaning that it isn't necessarily a whole number. You can get the number of pixels the document is scrolled vertically from the [scrollY](Web-API-Window-scrollY--5acf7278f3.md) property.

## Value

A double-precision floating-point value indicating the number of pixels by which the document is currently scrolled horizontally from the origin, where a positive value means the content is scrolled to the right (to reveal more content to the right). In more technical terms, `scrollX` returns the X coordinate of the left edge of the current [viewport](../glossary/Glossary-Viewport--80a2af57d9.md). If the document isn't scrolled at all left or right, then `scrollX` is 0. If there is no viewport, the returned value is 0. If the document is rendered on a subpixel-precise device, then the returned value is also subpixel-precise and may contain a decimal component.

> [!NOTE]
> If you need an integer value, you can use [Math.round()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-round--4b05bd0ea4.md) to round it off.

It's possible for `scrollX` to be negative if the document can be scrolled to the left from the initial containing block. For example, if the document is right-to-left and content grows to the left.

Safari responds to overscrolling by updating `scrollX` beyond the maximum scroll position (unless the default "bounce" effect is disabled, such as by setting [overscroll-behavior](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) to `none`), while Chrome and Firefox do not.

This property is read-only. To scroll the window to a particular place, use [Window.scroll()](Web-API-Window-scroll--a91fd37189.md).

## Examples

This example checks the current horizontal scroll position of the document. If it's greater than 400 pixels, the window is scrolled back to the beginning.

```js
if (window.scrollX > 400) {
  window.scroll(0, 0);
}
```

## Notes

The `pageXOffset` property is an alias for the `scrollX` property. This means if you haven't re-assigned either property, `window.pageXOffset === window.scrollX` is always true.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollX)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/scrollX)

## See also

- [Window.scrollY](Web-API-Window-scrollY--5acf7278f3.md)
