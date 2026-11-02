---
title: MDN — Scroll chaining
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Scroll_chaining
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd7efee9f89ad30ce7b951960f589405e53ec74b0ca956be18cb67becd3160ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — Scroll chaining

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Scroll boundary](Glossary-Scroll_boundary--fd9c1203e8.md) · [Scroll container](Glossary-Scroll_container--a79b6c362a.md) · [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS overscroll behavior](../web-css/Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [CSS scroll anchoring](../web-css/Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) · [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_chaining) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scroll_chaining/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/scroll_chaining/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Scroll chaining** refers to the behavior observed when a user scrolls past the [Scroll boundary](Glossary-Scroll_boundary--fd9c1203e8.md) of a scrollable element, causing scrolling on an ancestor element.

When a user scrolls within a scrollable element such as a `<div>` or `<textarea>` and the [scrollport](Glossary-Scroll_container--a79b6c362a.md) boundary (top, bottom, left or right) of the scrollable element is reached, there may be a "chained effect" in which the scroll action is seamlessly propagated to the parent element. This behavior creates a continuous scrolling experience, both vertically and horizontally.

A **scroll chain** is the order of scrollable elements where the scrolling action passes from one element to another. This happens when an inner element is scrolled to its limit, and the scrolling continues to its parent element, creating a 'chain' of scrolling actions. Chaining typically recurses up the containing block.

## See also

- [overscroll-behavior](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md) CSS property
- [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS overscroll behavior](../web-css/Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
- [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
- [CSS scroll anchoring](../web-css/Web-CSS-Guides-Scroll_anchoring--dd77b62b61.md) module
