---
title: MDN — CSS transitions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fddcccbdb6c6565ae91eab4278c0703b80a9ce457b0c9ec6b99c8e65ce88dc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
---

# MDN — CSS transitions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: transitioncancel event](../web-api/Web-API-Element-transitioncancel_event--34eb82872c.md) · [Element: transitionend event](../web-api/Web-API-Element-transitionend_event--0c6ee4534b.md) · [Element: transitionrun event](../web-api/Web-API-Element-transitionrun_event--222124034d.md) · [Element: transitionstart event](../web-api/Web-API-Element-transitionstart_event--f1940a427d.md) · [TransitionEvent](../web-api/Web-API-TransitionEvent--df0923b7a8.md) · [TransitionEvent: TransitionEvent() constructor](../web-api/Web-API-TransitionEvent-TransitionEvent--ebe2f11bf5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/transitions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/transitions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-transitions-1/', 'https://drafts.csswg.org/css-transitions-2/']`

## Reference text

The **CSS transitions** module specifies functionality for creating gradual transitions between different CSS property values. The behavior of these transitions can be controlled by specifying their easing function, duration, and other values.

Normally, when the value of a CSS property changes, the result of the change from the old value to the new value is immediate. The CSS transitions module enables controlling a progression from the old property state to the new state over a specified period of time. It also provides event handlers to allow code to be run in response to different stages of a transition being reached.

In certain cases, there is no originating "from" value for a transition. For example, if an element gets added to the DOM, the styles defined are for the "to" state. This module provides the [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) at-rule, which enables defining starting styles for such cases. The module also defines how discrete property values should be transitioned, such as transitioning the discretely animated [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property from the `none` value to a displayed value.

## Reference

### Properties

- [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md)
- [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md)
- [transition-delay](Web-CSS-Reference-Properties-transition-delay--d828bb0437.md)
- [transition-duration](Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md)
- [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property)
- [transition-timing-function](Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)

### At rules

- [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)

### Interfaces

- [CSSStartingStyleRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSStartingStyleRule)
- [CSSTransition](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransition)
  - [transitionProperty](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransition/transitionProperty) property
- [TransitionEvent](../web-api/Web-API-TransitionEvent--df0923b7a8.md)
  - [TransitionEvent()](../web-api/Web-API-TransitionEvent-TransitionEvent--ebe2f11bf5.md) constructor
  - [TransitionEvent.propertyName](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/propertyName) property
  - [TransitionEvent.elapsedTime](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/elapsedTime) property
  - [TransitionEvent.pseudoElement](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/pseudoElement) property
  - [transitioncancel](../web-api/Web-API-Element-transitioncancel_event--34eb82872c.md) event
  - [transitionend](../web-api/Web-API-Element-transitionend_event--0c6ee4534b.md) event
  - [transitionrun](../web-api/Web-API-Element-transitionrun_event--222124034d.md) event
  - [transitionstart](../web-api/Web-API-Element-transitionstart_event--f1940a427d.md) event

## Guides

- [Using CSS transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md)
  - : Step-by-step tutorial explaining how to create transitions using CSS. This article describes each relevant CSS property and explains how they interact with each other.
- [Animating `display`](Web-CSS-Reference-Properties-display--50b77cc262.md)
  - : Transitioning to and from the `none` value of the discretely animated [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property.
- [Transitioning a popover](Web-CSS-Reference-Properties-overlay--fddcab66ec.md) and [transitioning a `<dialog>`](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md)
  - : Examples of transitioning from [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) to final [:popover-open](https://developer.mozilla.org/en-US/docs/Web/CSS/:popover-open) and [:open](Web-CSS-Reference-Selectors--open--2f985f79c4.md) pseudo-class styles.

## Related concepts

- [interpolate-size](Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md) property
- [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md) function
- [Intrinsic size](https://developer.mozilla.org/en-US/docs/Glossary/Intrinsic%20size) glossary term

- [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) module:
  - [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) data-type

- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module:
  - [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand
  - [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md)
  - [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md)
  - [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md)
  - [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md)
  - [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md)
  - [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)
  - [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md)
  - [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)

- [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md) module:
  - [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)
  - [transform-box](Web-CSS-Reference-Properties-transform-box--46fa0d1cea.md)
  - [transform-origin](Web-CSS-Reference-Properties-transform-origin--61efa842a8.md)
  - [transform-style](Web-CSS-Reference-Properties-transform-style--5cd95aa351.md)

- [CSS scroll snap](Web-CSS-Guides-Scroll_snap--4f97903a2d.md) module:
  - [scroll-snap-type](Web-CSS-Reference-Properties-scroll-snap-type--fde7266e02.md)
  - [scroll-padding](Web-CSS-Reference-Properties-scroll-padding--a01b1a3548.md)
  - [scroll-snap-align](Web-CSS-Reference-Properties-scroll-snap-align--391483bab6.md)
  - [scroll-margin](Web-CSS-Reference-Properties-scroll-margin--946a7da856.md)
  - [scroll-snap-stop](Web-CSS-Reference-Properties-scroll-snap-stop--80e71292bf.md)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Transitions)

## See also

- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md)
- [ViewTransition](../web-api/Web-API-ViewTransition--46e9c090bf.md) interface
- [PageTransitionEvent](https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent) interface
