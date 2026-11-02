---
title: MDN — Scroll container
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Scroll_container
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6235668167294eb770b65ead8e76a73ef48b66d950790ea4975110f5280f6b68
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — Scroll container

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md) · [Element: scrollTo() method](../web-api/Web-API-Element-scrollTo--1ed48dd90c.md) · [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS overscroll behavior](../web-css/Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_container) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scroll_container/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scroll_container/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **scroll container** is an element box whose content can be scrolled, whether or not scroll bars are present. An element box becomes a scroll container when its [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) property (or [overflow-x](../web-css/Web-CSS-Reference-Properties-overflow-x--91e14fea6d.md) or [overflow-y](../web-css/Web-CSS-Reference-Properties-overflow-y--347f136cb2.md)) is set to `scroll`, `auto`, or `hidden`.

Each scroll container `overflow` value controls when scroll bars are shown:

- `scroll`: Scroll bars are always shown, if the platform displays them.
- `auto`: Scroll bars are shown only when the content overflows the box.
- `hidden`: No scroll bars are shown, and the user can't scroll the content directly, but it can still be scrolled programmatically, for example with [Element.scrollTo()](../web-api/Web-API-Element-scrollTo--1ed48dd90c.md) or by focusing an element inside it.

A scroll container always:

- Establishes a new block formatting context, so it contains floats and its margins don't collapse with its children's margins.
- Scts as the reference box for descendants with [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md) set to `sticky`.
- Has an automatic minimum size of 0 when it is a flex or grid item, so it can shrink smaller than its content.

## Scrollport

A scroll container has a **scrollport** — this is the visible part of a scroll container and coincides with the scroll container's padding box. Scrolling moves content into and out of the scrollport for viewing.

## See also

- [Learn: Overflowing content](../learn_web_development/Learn_web_development-Core-Styling_basics-Overflow--366d8de2dc.md)
- [Scroll snapping](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap), including [scroll snap container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap#scroll_snap_container)
- [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS overscroll behavior](../web-css/Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
- [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
- [CSS scroll-driven animations](../web-css/Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
