---
title: MDN — CSSOM view API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6780425184273a74c618c5eb89e0eee8c0de76bc055faa4d5107ec63f1fc8aa5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — CSSOM view API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md) · [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: caretPositionFromPoint() method](Web-API-Document-caretPositionFromPoint--14e525f16e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssom_view_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/cssom_view_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://drafts.csswg.org/cssom-view/`

## Reference text

[MDN DefaultAPISidebar — CSSOM view API](https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API)

The **CSSOM view API** lets you manipulate the visual view of a document, including getting the position of element layout boxes, obtaining the width or height of the viewport through script, and also scrolling an element.

## Guides

- [Coordinate systems](Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md)
  - : The coordinate systems used to specify a position in a display context such as a window on a monitor, a viewport on a mobile device, or a position on a sheet of paper when printing.
- [Viewport concepts](../web-css/Web-CSS-Guides-CSSOM_view-Viewport_concepts--56b832496b.md)
  - : The concept of the viewport — what it is, its impact in terms of CSS, SVG, and mobile devices — and the difference between the visual viewport and the layout viewport.

## Interfaces

- [MediaQueryList](Web-API-MediaQueryList--fc68bb5536.md)
- [MediaQueryListEvent](https://developer.mozilla.org/en-US/docs/Web/API/MediaQueryListEvent)
- [Screen](Web-API-Screen--917ff84eff.md)
- [CaretPosition](https://developer.mozilla.org/en-US/docs/Web/API/CaretPosition)
- [VisualViewport](Web-API-VisualViewport--29d9bf0474.md)

## Extensions to other interfaces

This module adds properties, methods, and events to interfaces defined in other specifications.

### Extensions to Window

- [devicePixelRatio](Web-API-Window-devicePixelRatio--1abff58403.md)
- [innerHeight](Web-API-Window-innerHeight--648865ad8b.md)
- [innerWidth](Web-API-Window-innerWidth--e08abb038f.md)
- [matchMedia()](Web-API-Window-matchMedia--8e8b5413b9.md)
- [moveBy()](Web-API-Window-moveBy--8a8fab66b5.md)
- [moveTo()](Web-API-Window-moveTo--66ecb34814.md)
- [outerHeight](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerHeight)
- [outerWidth](https://developer.mozilla.org/en-US/docs/Web/API/Window/outerWidth)
- `pageXOffset` (see [scrollX](Web-API-Window-scrollX--0f6030106d.md))
- `pageYOffset` (see [scrollY](Web-API-Window-scrollY--5acf7278f3.md))
- [resizeBy()](Web-API-Window-resizeBy--8a9c08d0e7.md)
- [resizeTo()](https://developer.mozilla.org/en-US/docs/Web/API/Window/resizeTo)
- [screen](https://developer.mozilla.org/en-US/docs/Web/API/Window/screen)
- [screenLeft](Web-API-Window-screenLeft--e55b03b17b.md)
- [screenTop](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenTop)
- [screenX](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenX)
- [screenY](https://developer.mozilla.org/en-US/docs/Web/API/Window/screenY)
- [visualViewport](https://developer.mozilla.org/en-US/docs/Web/API/Window/visualViewport)
- [scroll()](Web-API-Window-scroll--a91fd37189.md)
- [scrollBy()](Web-API-Window-scrollBy--370015cabe.md)
- [scrollTo()](Web-API-Window-scrollTo--335efd6545.md)
- [scrollX](Web-API-Window-scrollX--0f6030106d.md)
- [scrollY](Web-API-Window-scrollY--5acf7278f3.md)
- [resize](Web-API-Window-resize_event--6c708211e3.md) event

### Extensions to Document

- [elementFromPoint()](Web-API-Document-elementFromPoint--992867c574.md)
- [caretPositionFromPoint()](Web-API-Document-caretPositionFromPoint--14e525f16e.md)
- [scrollingElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/scrollingElement)
- [scroll](Web-API-Document-scroll_event--70a73e1bf2.md) event
- [scrollend](Web-API-Document-scrollend_event--95695a78cc.md) event

### Extensions to Element

- [checkVisibility()](Web-API-Element-checkVisibility--1c22de7f2a.md)
- [clientHeight](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientHeight)
- [clientLeft](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientLeft)
- [clientTop](Web-API-Element-clientTop--cb6fb8fa83.md)
- [clientWidth](https://developer.mozilla.org/en-US/docs/Web/API/Element/clientWidth)
- [currentCSSZoom](Web-API-Element-currentCSSZoom--64b8a00da1.md)
- [getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md)
- [getClientRects()](Web-API-Element-getClientRects--359330b661.md)
- [scroll()](Web-API-Element-scroll--f9f1a15513.md)
- [scrollBy()](Web-API-Element-scrollBy--a966e2487c.md)
- [scrollHeight](Web-API-Element-scrollHeight--b28b5ce8db.md)
- [scrollIntoView()](Web-API-Element-scrollIntoView--cbe524ef0a.md)
- [scrollLeft](Web-API-Element-scrollLeft--90816433f1.md)
- [scrollTo()](Web-API-Element-scrollTo--1ed48dd90c.md)
- [scrollTop](Web-API-Element-scrollTop--36fc8b47d3.md)
- [scrollWidth](Web-API-Element-scrollWidth--f423a006c0.md)
- [scroll](Web-API-Element-scroll_event--e0fdf572f6.md) event
- [scrollend](Web-API-Element-scrollend_event--69da7c7414.md) event

### Extensions to HTMLElement

- [offsetHeight](Web-API-HTMLElement-offsetHeight--703207bce1.md)
- [offsetLeft](Web-API-HTMLElement-offsetLeft--6d7c924a98.md)
- [offsetParent](Web-API-HTMLElement-offsetParent--16aa972a6b.md)
- [offsetTop](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetTop)
- [offsetWidth](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/offsetWidth)

### Extensions to HTMLImageElement

- [x](Web-API-HTMLImageElement-x--aaec04d123.md)
- [y](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/y)

### Extensions to Range

- [getBoundingClientRect()](https://developer.mozilla.org/en-US/docs/Web/API/Range/getBoundingClientRect)
- [getClientRects()](https://developer.mozilla.org/en-US/docs/Web/API/Range/getClientRects)

### Extensions to MouseEvent

- [clientX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientX)
- [clientY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/clientY)
- [offsetX](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetX)
- [offsetY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/offsetY)
- [pageX](Web-API-MouseEvent-pageX--151893a832.md)
- [pageY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/pageY)
- [screenY](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/screenY)
- [x](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/x)
- [y](https://developer.mozilla.org/en-US/docs/Web/API/MouseEvent/y)

This module defines geometric utility methods that apply to the [Text](Web-API-Text--2792566aeb.md), [Element](Web-API-Element--269bf6482f.md), [CSSPseudoElement](Web-API-CSSPseudoElement--52374f429f.md), and [Document](Web-API-Document--50ea3a2869.md) interfaces. These `GeometryUtils` features are not yet implemented in any browser.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSOM_view_API)

## See also

- [CSS Object Model (CSSOM)](Web-API-CSS_Object_Model--bfdc281145.md) API
- [CSSOM view](../web-css/Web-CSS-Guides-CSSOM_view--bb376b7a69.md) module
- [CSS overflow](../web-css/Web-CSS-Guides-Overflow--04cf47984e.md) module
- [CSS overscroll behavior](../web-css/Web-CSS-Guides-Overscroll_behavior--44ffceddfe.md) module
- [CSS scroll snap](../web-css/Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module
- [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md)
- [Layout viewport](https://developer.mozilla.org/en-US/docs/Glossary/Layout%20viewport)
- [Visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/Visual%20viewport)
- [zoom](../web-css/Web-CSS-Reference-Properties-zoom--59ec54421b.md)
- [CSSOM](https://developer.mozilla.org/en-US/docs/Glossary/CSSOM)
- [CSS pixel](https://developer.mozilla.org/en-US/docs/Glossary/CSS%20pixel)
- [Scroll container](https://developer.mozilla.org/en-US/docs/Glossary/Scroll%20container)
- [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md)
