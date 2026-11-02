---
title: MDN — CSS scroll anchoring
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_anchoring
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 88ec0ef57790e541c8639d0481dec8e599ad742c5609096151b1fea16f23fd43
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — CSS scroll anchoring

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) · [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) · [Overview of scroll anchoring](Web-CSS-Guides-Scroll_anchoring-Overview--f9c490b84b.md) · [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) · [`overflow-anchor` CSS property](Web-CSS-Reference-Properties-overflow-anchor--c8d366d171.md) · [`overscroll-behavior` CSS property](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_anchoring) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll_anchoring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/scroll_anchoring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-scroll-anchoring/`

## Reference text

The **CSS scroll anchoring** module defines a mechanism to prevent page movement due to DOM changes above the visible region of a scrolling box while the user is consuming the visible content.

Scroll anchoring attempts to keep the user's view of the document stable across layout changes. It works by selecting a DOM node (the anchor node) whose movement is used to determine adjustments to the scroll position. The anchor node is always a descendant of the scrolling box.

For scroll containers that are [snapped](https://developer.mozilla.org/en-US/docs/Glossary/Scroll_snap) to an element, scroll anchoring is limited to adjustments that would be allowed by re-snapping.

## Reference

### Properties

- [overflow-anchor](Web-CSS-Reference-Properties-overflow-anchor--c8d366d171.md)

## Glossary terms

- [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container)
- [Scroll snap](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20snap)

## Guides

- [Overview of scroll anchoring](Web-CSS-Guides-Scroll_anchoring-Overview--f9c490b84b.md)
  - : What is scroll anchoring, suppression triggers, and when and how to enable and disable this browser feature.

## Related concepts

- [overscroll-behavior](Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Scroll_anchoring)

## See also

- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
- [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
