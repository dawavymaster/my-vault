---
title: MDN — TransitionEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3f40563090c81c1c5e23f6ee4529d84fde37671376ee2f4449ed152cb0c4b5f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — TransitionEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: transitioncancel event](Web-API-Element-transitioncancel_event--34eb82872c.md) · [Element: transitionend event](Web-API-Element-transitionend_event--0c6ee4534b.md) · [Element: transitionrun event](Web-API-Element-transitionrun_event--222124034d.md) · [Element: transitionstart event](Web-API-Element-transitionstart_event--f1940a427d.md) · [Event](Web-API-Event--dafe6b375e.md) · [TransitionEvent: TransitionEvent() constructor](Web-API-TransitionEvent-TransitionEvent--ebe2f11bf5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transitionevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transitionevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TransitionEvent`

## Reference text

The **`TransitionEvent`** interface represents events providing information related to [transitions](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent)

## Constructor

- [TransitionEvent()](Web-API-TransitionEvent-TransitionEvent--ebe2f11bf5.md)
  - : Creates a `TransitionEvent` event with the given parameters.

## Instance properties

_Also inherits properties from its parent [Event](Web-API-Event--dafe6b375e.md)_.

- [TransitionEvent.animation](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/animation) *[read-only]*
  - : A [CSSTransition](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransition) read-only property containing the animation associated with the event.
- [TransitionEvent.propertyName](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/propertyName) *[read-only]*
  - : A string containing the name CSS property associated with the transition.
- [TransitionEvent.elapsedTime](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/elapsedTime) *[read-only]*
  - : A `float` giving the amount of time the transition has been running, in seconds, when this event fired. This value is not affected by the [transition-delay](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md) property.
- [TransitionEvent.pseudoElement](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/pseudoElement) *[read-only]*
  - : A string, starting with `::`, containing the name of the [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) the animation runs on. If the transition doesn't run on a pseudo-element but on the element, an empty string: `''`.

## Types of `TransitionEvent`

- [transitioncancel](Web-API-Element-transitioncancel_event--34eb82872c.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) has been canceled.
- [transitionend](Web-API-Element-transitionend_event--0c6ee4534b.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) has finished playing.
- [transitionrun](Web-API-Element-transitionrun_event--222124034d.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) is created (i.e., when it is added to a set of running transitions), though not necessarily started.
- [transitionstart](Web-API-Element-transitionstart_event--f1940a427d.md)
  - : An [Event](Web-API-Event--dafe6b375e.md) fired when a [CSS transition](../web-css/Web-CSS-Guides-Transitions--20447be368.md) has started transitioning.

## Instance methods

_Also inherits methods from its parent [Event](Web-API-Event--dafe6b375e.md)_.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent)

## See also

- [Using CSS transitions](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md)
- CSS properties: [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md), [transition-delay](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md), [transition-duration](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property), [transition-timing-function](../web-css/Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)
- CSS at-rules: [@starting-style](../web-css/Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)
