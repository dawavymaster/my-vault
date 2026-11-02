---
title: MDN — CSS overscroll behavior
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Overscroll_behavior
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe4e2306e8fc6d66181d17f3ee6667d95125ff49ef31a6a6439b69cf1786607f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 370
---

# MDN — CSS overscroll behavior

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll boundary](../glossary/Glossary-Scroll_boundary--fd9c1203e8.md) · [Scroll chaining](../glossary/Glossary-Scroll_chaining--a52aa6adbf.md) · [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) · [Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) · [Document: scroll event](../web-api/Web-API-Document-scroll_event--70a73e1bf2.md) · [Element: getBoundingClientRect() method](../web-api/Web-API-Element-getBoundingClientRect--9a9c63429b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Overscroll_behavior) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/overscroll_behavior/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/overscroll_behavior/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-overscroll/`

## Reference text

The **CSS overscroll behavior** module provides properties to control the behavior of a [scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) when its scroll position reaches the [scroll boundary](../glossary/Glossary-Scroll_boundary--fd9c1203e8.md). Controlling this aspect is particularly useful in scenarios where embedded scrollable areas should not trigger scrolling of the parent container.

When commenting on a blog, you might notice that if your comment exceeds the length of the provided [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md), scrolling beyond the end of the text area causes the entire blog to scroll. This is because reaching the end of a scrollable area, known as the [scroll boundary](../glossary/Glossary-Scroll_boundary--fd9c1203e8.md), can lead to scrolling other content or the entire page. This continuous scrolling experience is called [scroll chaining](../glossary/Glossary-Scroll_chaining--a52aa6adbf.md).

In situations where the contents of an element are larger than its container and [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) allows or defaults to scrolling (like in `<textarea>`), continued scrolling past the element's scrollable area will initiate scrolling in the parent element or the underlying page.

Conversely, scrolling through a website's terms and conditions and reaching the end of the content to enable a checkbox, may not force the page to scroll or bounce (as on a phone). This example shows that you can control overscroll behavior and prevent scroll chaining.

This module defines the overscroll behavior, enabling you to specify the actions when a user scrolls beyond the boundaries of a scrollable element.

## Reference

### CSS properties

- [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) shorthand
- [overscroll-behavior-block](Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md)
- [overscroll-behavior-inline](Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md)
- [overscroll-behavior-x](Web-CSS-Reference-Properties-overscroll-behavior-x--59d7c6ae4d.md)
- [overscroll-behavior-y](Web-CSS-Reference-Properties-overscroll-behavior-y--aa214eaa14.md)

### Glossary terms

- [Scroll boundary](../glossary/Glossary-Scroll_boundary--fd9c1203e8.md)
- [Scroll chaining](../glossary/Glossary-Scroll_chaining--a52aa6adbf.md)

## Guides

- [Learn: Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md)
  - : Learn what overflow is and how to manage it.

## Related concepts

- [`scrollbar`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-scrollbar_role--cf11673ee3.md) ARIA role
- [Containing block](Web-CSS-Guides-Display-Containing_block--db779886b9.md) concept
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module:
  - [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) shorthand property
    - [overflow-x](Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md)
    - [overflow-y](Web-CSS-Reference-Properties-overflow-y--347f136cb2.md)
    - [overflow-block](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-block)
    - [overflow-inline](Web-CSS-Reference-Properties-overflow-inline--e119afdb57.md)
  - [overflow-clip-margin](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow-clip-margin) property
  - [scroll-behavior](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-behavior) property
  - [text-overflow](Web-CSS-Reference-Properties-text-overflow--5e2eb0a55f.md) property
- [Scroll container](../glossary/Glossary-Scroll_container--a79b6c362a.md) and [scrollport](../glossary/Glossary-Scroll_container--a79b6c362a.md) glossary terms

- [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module:
  - [scroll-padding](Web-CSS-Reference-Properties-scroll-padding--a01b1a3548.md) shorthand property
  - [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md) property
  - [scroll-margin](Web-CSS-Reference-Properties-scroll-margin--946a7da856.md) shorthand property
  - [scroll-snap-stop](Web-CSS-Reference-Properties-scroll-snap-stop--80e71292bf.md) property
  - [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md) property

- [CSSOM view](Web-CSS-Guides-CSSOM_view--bb376b7a69.md) module:
  - [Element.getBoundingClientRect()](../web-api/Web-API-Element-getBoundingClientRect--9a9c63429b.md) method
  - [Element.scroll()](../web-api/Web-API-Element-scroll--f9f1a15513.md) method
  - [Element.scrollBy()](../web-api/Web-API-Element-scrollBy--a966e2487c.md) method
  - [Element.scrollIntoView()](../web-api/Web-API-Element-scrollIntoView--cbe524ef0a.md) method
  - [Element.scrollTo()](../web-api/Web-API-Element-scrollTo--1ed48dd90c.md) method
  - [scroll](../web-api/Web-API-Document-scroll_event--70a73e1bf2.md) Document event

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Overscroll_behavior)

## See also

- [CSS scroll anchoring](Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) module
- [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
- [CSS box model](Web-CSS-Guides-Box_model--e33c7bade5.md) module
- [CSS logical properties and values](Web-CSS-Guides-Logical_properties_and_values--77b9f3c020.md) module
