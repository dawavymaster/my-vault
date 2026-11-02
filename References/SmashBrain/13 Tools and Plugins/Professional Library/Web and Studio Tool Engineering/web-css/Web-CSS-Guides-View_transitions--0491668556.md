---
title: MDN — CSS view transitions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/View_transitions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b1e04f9d271cd137aa2457540db4b9d2e636eff4fafd08fec4fe508a92731a2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 230
---

# MDN — CSS view transitions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [CSSKeyframesRule](../web-api/Web-API-CSSKeyframesRule--3942b02b0d.md) · [Document: startViewTransition() method](../web-api/Web-API-Document-startViewTransition--436016824b.md) · [Element: startViewTransition() method](../web-api/Web-API-Element-startViewTransition--b51cd64b9a.md) · [PageRevealEvent](../web-api/Web-API-PageRevealEvent--68e6dbef14.md) · [PageSwapEvent](../web-api/Web-API-PageSwapEvent--e1b59cf0f5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/View_transitions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/view_transitions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/view_transitions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-view-transitions-1/', 'https://drafts.csswg.org/css-view-transitions-2/']`

## Reference text

The **CSS view transitions** module defines the behavior of the [View Transition API](../web-api/Web-API-View_Transition_API--5fc7f2d06c.md), which allows developers to create animated transitions between different states within a document and across documents. This module also defines the CSS properties and pseudo-elements for styling these transitions.

## Reference

### Properties

- [view-transition-class](Web-CSS-Reference-Properties-view-transition-class--649aa7b515.md)
- [view-transition-name](Web-CSS-Reference-Properties-view-transition-name--c7b8206823.md)
- [view-transition-scope](Web-CSS-Reference-Properties-view-transition-scope--a335448242.md)

### At-rules and descriptors

- [@view-transition](Web-CSS-Reference-At-rules--view-transition--1102a144e3.md)
  - [`navigation`](Web-CSS-Reference-At-rules--view-transition--1102a144e3.md) descriptor

### Selectors and pseudo-elements

- [:active-view-transition](Web-CSS-Reference-Selectors--active-view-transition--2811f14e30.md)
- [:active-view-transition-type()](Web-CSS-Reference-Selectors--active-view-transition-type--7a151784fc.md)
- [::view-transition](https://developer.mozilla.org/en-US/docs/Web/CSS/::view-transition)
- [::view-transition-image-pair()](Web-CSS-Reference-Selectors--view-transition-image-pair--103fa4689a.md)
- [::view-transition-group()](Web-CSS-Reference-Selectors--view-transition-group--da8ca977f0.md)
- [::view-transition-new()](Web-CSS-Reference-Selectors--view-transition-new--86fa2308a8.md)
- [::view-transition-old()](Web-CSS-Reference-Selectors--view-transition-old--f10fe7007a.md)

### Interfaces

- [CSSViewTransitionRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSViewTransitionRule)
- [ViewTransition](../web-api/Web-API-ViewTransition--46e9c090bf.md)
  - [ViewTransition.skipTransition()](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/skipTransition) method
  - [ViewTransition.updateCallbackDone](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/updateCallbackDone)
  - [ViewTransition.ready](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/ready)
  - [ViewTransition.finished](../web-api/Web-API-ViewTransition-finished--62e119c58a.md)
  - [ViewTransition.transitionRoot](https://developer.mozilla.org/en-US/docs/Web/API/ViewTransition/transitionRoot)
- [Document.startViewTransition()](../web-api/Web-API-Document-startViewTransition--436016824b.md) method
- [Document.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Document/activeViewTransition)
- [Element.startViewTransition()](../web-api/Web-API-Element-startViewTransition--b51cd64b9a.md) method
- [Element.activeViewTransition](https://developer.mozilla.org/en-US/docs/Web/API/Element/activeViewTransition)

## Guides

- [Using the View Transition API](../web-api/Web-API-View_Transition_API-Using--c38cdedf20.md)
  - : Explains how to create view transitions and customize transition animations, including manipulating active view transitions.
- [Using view transition types](../web-api/Web-API-View_Transition_API-Using_types--9234027e49.md)
  - : Shows how to use types along with same-document view transitions and cross-document view transitions.
- [Using element-scoped view transitions](../web-api/Web-API-View_Transition_API-Using_element-scoped--f02bde6b44.md)
  - : Covers how element-scoped view transitions work, and how to use them.

## Related concepts

- [pagereveal](../web-api/Web-API-PageRevealEvent--68e6dbef14.md) event
- [pageswap](../web-api/Web-API-PageSwapEvent--e1b59cf0f5.md) event
- [Document.visibilityState](https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilityState)

- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
  - [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md)
  - [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)
  - [CSSKeyframesRule](../web-api/Web-API-CSSKeyframesRule--3942b02b0d.md)
  - [CSSStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleRule)
  - [Web animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md)

- [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md) module
  - [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
  - [transform-function](Web-CSS-Reference-Values-transform-function--b633cc70ef.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/View_transitions)

## See also

- [Pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
- [Functional pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)
- [Learn: Pseudo-classes and pseudo-elements](../learn_web_development/Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md)
