---
title: 'MDN — TransitionEvent: TransitionEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/TransitionEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9cf5abf8d1af560ce5e6ea944ce81e0c620618b99548ac4512332f3b8ac000bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
---

# MDN — TransitionEvent: TransitionEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md) · [Using CSS transitions](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md) · [`animation-delay` CSS property](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) · [`transition` CSS property](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md) · [`transition-delay` CSS property](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md) · [`transition-duration` CSS property](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/TransitionEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transitionevent/transitionevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transitionevent/transitionevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.TransitionEvent.TransitionEvent`

## Reference text

The **`TransitionEvent()`** constructor returns a new [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md) object, representing an event in relation with a transition.

## Syntax

```js-nolint
new TransitionEvent(type)
new TransitionEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the event.
    It is case-sensitive and browsers set it to `transitionrun`, `transitionstart`, `transitionend`, or `transitioncancel`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, can have the following properties:
    - `animation` *[optional]*
      - : A [CSSTransition](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransition) representing the animation associated with the event.
        It defaults to `null`.
    - `propertyName` *[optional]*
      - : A string containing the name of the CSS property associated with the transition.
        It defaults to `""`.
    - `elapsedTime` *[optional]*
      - : A number giving the amount of time the animation has been running,
        in seconds, when this event fired, excluding any time the animation was paused.
        For an `"animationstart"` event, `elapsedTime` is `0.0` unless there was a negative value for [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md),
        in which case the event will be fired with `elapsedTime` containing `(-1 * delay)`.
        It defaults to `0.0`.
    - `pseudoElement` *[optional]*
      - : A string, defaulting with `"::"`, containing the name of the [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) the animation runs on.
        If the animation doesn't run on a pseudo-element but on the element, an empty string: `""`.
        It defaults to `""`.

### Return value

A new [TransitionEvent](Web-API-TransitionEvent--df0923b7a8.md) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/TransitionEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransitionEvent/TransitionEvent)

## See also

- [Using CSS transitions](../web-css/Web-CSS-Guides-Transitions-Using--eab0150103.md)
- CSS properties: [transition](../web-css/Web-CSS-Reference-Properties-transition--5d723926a0.md), [transition-delay](../web-css/Web-CSS-Reference-Properties-transition-delay--d828bb0437.md),
  [transition-duration](../web-css/Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md), [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property),
  [transition-timing-function](../web-css/Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md).
