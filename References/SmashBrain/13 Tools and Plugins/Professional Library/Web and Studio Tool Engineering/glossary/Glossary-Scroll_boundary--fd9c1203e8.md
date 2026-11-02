---
title: MDN — Scroll boundary
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Scroll_boundary
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aaf693b30a2f58c08b51c6317c5f5e4ef6ce43b168ac8d0292b3c6f6d2b21404
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 341
---

# MDN — Scroll boundary

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll chaining](Glossary-Scroll_chaining--a52aa6adbf.md) · [Scroll container](Glossary-Scroll_container--a79b6c362a.md) · [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS overscroll behavior](../web-css/Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [CSS scroll anchoring](../web-css/Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) · [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_boundary) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scroll_boundary/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scroll_boundary/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **scroll boundary** is the point at which a scrollable element cannot be scrolled any further in a particular direction, either at the top or bottom (or left/right for horizontal scrolling). This typically is the edge of the [scrollport](Glossary-Scroll_container--a79b6c362a.md).

When the content of a [scroll container](Glossary-Scroll_container--a79b6c362a.md) does not exceed the container size in the scrolling direction, the container is considered to be at its scroll boundary at all times. This is because there's no extra content to scroll through. If the content is prevented from scrolling, such as when [overflow: hidden](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow) is set, the element is not a scroll container, and therefore, there is no scroll boundary.

When the scroll boundary of the scrollport is reached by a user scrolling the content, a visual effect such as a bounce or a functional action like pull-to-refresh on mobile devices may occur. This default browser behavior is called the **boundary default action**.

For example, on mobile devices, dragging a page downward when already at the top causes a bounce effect and sometimes triggers a page refresh. This bounce or refresh is the boundary default action.

Boundary default actions can be local or non-local.

- A **local boundary default** is the action that occurring at the boundary of a specific scrollable area confined to that element. This action is considered _local_ as it does not affect any ancestor containers or the rest of the webpage.

- A **non-local boundary default action** is when reaching the scroll boundary of a scroll container has effects beyond the specific element being scrolled. An example of this is [scroll chaining](Glossary-Scroll_chaining--a52aa6adbf.md), where reaching the scroll boundary of one element triggers scrolling in a parent or ancestor element, and possibly even initiating a page-wide action, such as navigation.

## See also

- [overscroll-behavior](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) CSS property
- [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS overscroll behavior](../web-css/Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
- [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
- [CSS scroll anchoring](../web-css/Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) module
