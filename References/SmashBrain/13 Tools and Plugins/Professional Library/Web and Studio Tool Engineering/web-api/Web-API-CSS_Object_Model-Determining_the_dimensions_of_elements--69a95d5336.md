---
title: MDN — Determining the dimensions of elements
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Determining_the_dimensions_of_elements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e32a2789c58d689e5db53c987ba14eea4ffef91953c48da871d1007e46f4c6c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — Determining the dimensions of elements

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: getBoundingClientRect() method](Web-API-Element-getBoundingClientRect--9a9c63429b.md) · [Element: scrollHeight property](Web-API-Element-scrollHeight--b28b5ce8db.md) · [Element: scrollWidth property](Web-API-Element-scrollWidth--f423a006c0.md) · [HTMLElement: offsetHeight property](Web-API-HTMLElement-offsetHeight--703207bce1.md) · [`height` CSS property](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) · [`max-height` CSS property](../web-css/Web-CSS-Reference-Properties-max-height--465bc59496.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Determining_the_dimensions_of_elements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/determining_the_dimensions_of_elements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_object_model/determining_the_dimensions_of_elements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — CSSOM](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Determining_the_dimensions_of_elements)

There are several properties you can look at in order to determine the width and height of elements, and it can be tricky to determine which is the right one for your needs. This article is designed to help you make that decision. Note that all these properties are read-only. If you want to set the width and height of an element, use [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) and [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) or the overriding [min-width](../web-css/Web-CSS-Reference-Properties-min-width--d983542a20.md) and [max-width](../web-css/Web-CSS-Reference-Properties-max-width--b49537626f.md), and [min-height](../web-css/Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md) and [max-height](../web-css/Web-CSS-Reference-Properties-max-height--465bc59496.md) properties.

## How much room does it use up?

If you need to know the total amount of space an element occupies, including the width of the visible content, scrollbars (if any), padding, and border, you want to use the [HTMLElement.offsetWidth](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetWidth) and [HTMLElement.offsetHeight](Web-API-HTMLElement-offsetHeight--703207bce1.md) properties. Most of the time these are the same as width and height of [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md), when there aren't any transforms applied to the element. In case of transforms, the `offsetWidth` and `offsetHeight` returns the element's layout width and height, while `getBoundingClientRect()` returns the rendering width and height. As an example, if the element has `width: 100px;` and `transform: scale(0.5);` the `getBoundingClientRect()` will return 50 as the width, while `offsetWidth` will return 100. Another difference is that `offsetWidth` and `offsetHeight` round the values to integers, while `getBoundingClientRect()` provides more precise decimal point values.

[Source image: How the offsetWidth and offsetHeight properties are determined, considering padding, borders, and margin sizes](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Determining_the_dimensions_of_elements/dimensions-offset.png)

## What's the size of the displayed content?

If you need to know how much space the actual displayed content takes up, including padding but not including the border, margins, or scrollbars, you want to use the [Element.clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth) and [Element.clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight) properties:

[Source image: How the clientWidth and clientHeight properties are determined, considering padding, borders, and margin sizes](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Object_Model/Determining_the_dimensions_of_elements/dimensions-client.png)

## How big is the content?

If you need to know the actual size of the content, regardless of how much of it is currently visible, you need to use the [Element.scrollWidth](Web-API-Element-scrollWidth--f423a006c0.md) and [Element.scrollHeight](Web-API-Element-scrollHeight--b28b5ce8db.md) properties. These return the width and height of the entire content of an element, even if only part of it is presently visible due to the use of scroll bars.

For example, if a 600x400 pixel element is being displayed inside a 300x300 pixel scroll container, `scrollWidth` will return 600 while `scrollHeight` will return 400.

## See also

- [The CSSOM View Module](https://drafts.csswg.org/cssom-view/) specification
- [MSDN: Measuring Element Dimension and Location](https://learn.microsoft.com/en-us/previous-versions/hh781509(v=vs.85))
