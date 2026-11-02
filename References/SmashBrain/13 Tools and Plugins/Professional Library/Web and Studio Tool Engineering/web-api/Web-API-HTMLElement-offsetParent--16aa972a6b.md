---
title: 'MDN — HTMLElement: offsetParent property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetParent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8fe7bd269f03581ca1e7abf616f8ac9c5dcebc64a988b223063aea9cdaa8d73d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — HTMLElement: offsetParent property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLElement: offsetLeft property](Web-API-HTMLElement-offsetLeft--6d7c924a98.md) · [Layout and the containing block](../web-css/Web-CSS-Guides-Display-Containing_block--db779886b9.md) · [`zoom` CSS property](../web-css/Web-CSS-Reference-Properties-zoom--59ec54421b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetParent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/offsetparent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlelement/offsetparent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLElement.offsetParent`

## Reference text

The **`HTMLElement.offsetParent`** read-only property returns a
reference to the element which is the closest (nearest in the containment hierarchy)
positioned ancestor element.

A positioned ancestor might be:

- a [containing block](../web-css/Web-CSS-Guides-Display-Containing_block--db779886b9.md) for absolutely-positioned elements
- an element with a different effective [zoom](../web-css/Web-CSS-Reference-Properties-zoom--59ec54421b.md) value (that is, the product of all zoom scales of its parents) from this element
- `td`, `th`, `table` in case the element itself is static positioned.

If there is no positioned ancestor element, the `body` is returned.

> [!NOTE]
> `offsetParent` returns `null` in the following situations:
>
> - The element or any ancestor has the `display` property set to
>   `none`.
> - The element has the `position` property set to `fixed` and its containing block is the viewport.
>   If the containing block is not the viewport, `offsetParent` returns the nearest ancestor that forms
>   a containing block, for example, an ancestor with `transform`, `perspective`, or `filter` styles set.
> - The element is `<body>` or `<html>`.

`offsetParent` is useful because
[offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetTop) and
[offsetLeft](Web-API-HTMLElement-offsetLeft--6d7c924a98.md) are relative to its padding edge.

## Value

An object reference to the element in which the current element is offset.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetParent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetParent)
