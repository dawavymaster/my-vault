---
title: MDN — CSSOM view
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/CSSOM_view
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aeeac78e33c2de8e5a7a02355e7066a9dfdaf49c64f5f0cdbb35c95478e6aa6c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 219
---

# MDN — CSSOM view

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md) · [Coordinate systems](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Document: scroll event](../web-api/Web-API-Document-scroll_event--70a73e1bf2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/CSSOM_view) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cssom_view/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/cssom_view/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/cssom-view/`

## Reference text

The **CSSOM view** module lets you manipulate the visual view of a document, including getting the position of element layout boxes, obtaining the width or height of the viewport through script, and also scrolling an element.

## Reference

### Events

- [Window](../web-api/Web-API-Window--0813be973f.md) events:
  - [resize](../web-api/Web-API-Window-resize_event--6c708211e3.md)
- [VisualViewport](../web-api/Web-API-VisualViewport--29d9bf0474.md) events:
  - [resize](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/resize_event)
  - [scroll](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/scroll_event)
  - [scrollend](https://developer.mozilla.org/en-US/docs/Web/API/VisualViewport/scrollend_event)
- [Document](../web-api/Web-API-Document--50ea3a2869.md) events
  - [scroll](../web-api/Web-API-Document-scroll_event--70a73e1bf2.md)
  - [scrollend](../web-api/Web-API-Document-scrollend_event--95695a78cc.md)
- [Element](../web-api/Web-API-Element--269bf6482f.md) events
  - [scroll](../web-api/Web-API-Element-scroll_event--e0fdf572f6.md)
  - [scrollend](../web-api/Web-API-Element-scrollend_event--69da7c7414.md)
- [MediaQueryList](../web-api/Web-API-MediaQueryList--fc68bb5536.md) events
  - [change](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryList/change_event)

### Glossary terms

- [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md)
- [Layout viewport](https://developer.mozilla.org/en-US/docs/Glossary/Layout%20viewport)
- [Visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/Visual%20viewport)

### API

For the JavaScript API defined by this module, see the [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md) documentation.

## Guides

- [Coordinate systems](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md)
  - : The coordinate systems used to specify a position in a display context such as a window on a monitor, a viewport on a mobile device, or a position on a sheet of paper when printing.
- [Viewport concepts](Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)
  - : The concept of the viewport — what it is, its impact in terms of CSS, SVG, and mobile devices — and the difference between the visual viewport and the layout viewport.

## Related concepts

- [zoom](Web-CSS-Reference-Properties-zoom--59ec54421b.md)
- [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)

### Glossary terms

- [CSS object model (CSSOM)](https://developer.mozilla.org/en-US/docs/Glossary/CSSOM)
- [CSS pixel](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel)
- [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/CSSOM_view)

## See also

- [CSS Object Model (CSSOM)](../web-api/Web-API-CSS_Object_Model--bfdc281145.md) API
- [CSSOM view API](../web-api/Web-API-CSSOM_view_API--f7773632ba.md)
- [CSS viewport](Web-CSS-Guides-Viewport--8cef2a578f.md) module
- [CSS overflow](Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS overscroll behavior](Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
- [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
