---
title: MDN — AnimationEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07ee4554dcc7cdd4bf207cb131c2d4f8de3e43627c991ba75135a0587823bcad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — AnimationEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent: AnimationEvent() constructor](Web-API-AnimationEvent-AnimationEvent--0045fa8dfa.md) · [Event](Web-API-Event--dafe6b375e.md) · [Using CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [`@keyframes` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation` CSS property](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-composition` CSS property](../web-css/Web-CSS-Reference-Properties-animation-composition--95960b16eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.AnimationEvent`

## Reference text

The **`AnimationEvent`** interface represents events providing information related to [animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent)

## Constructor

- [AnimationEvent()](Web-API-AnimationEvent-AnimationEvent--0045fa8dfa.md)
  - : Creates an `AnimationEvent` event with the given parameters.

## Instance properties

_Also inherits properties from its parent [Event](Web-API-Event--dafe6b375e.md)_.

- [AnimationEvent.animation](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/animation) *[read-only]*
  - : A [CSSAnimation](https://developer.mozilla.org/en-US/docs/Web/API/CSSAnimation) read-only property representing the animation associated with the event.
- [AnimationEvent.animationName](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/animationName) *[read-only]*
  - : A string containing the value of the [animation-name](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md) that generated the animation.
- [AnimationEvent.elapsedTime](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/elapsedTime) *[read-only]*
  - : A `float` giving the amount of time the animation has been running, in seconds, when this event fired, excluding any time the animation was paused. For an `animationstart` event, `elapsedTime` is `0.0` unless there was a negative value for [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), in which case the event will be fired with `elapsedTime` containing `(-1 * delay)`.
- [AnimationEvent.pseudoElement](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/pseudoElement) *[read-only]*
  - : A string, starting with `'::'`, containing the name of the [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) the animation runs on. If the animation doesn't run on a pseudo-element but on the element, an empty string: `''`.

## Instance methods

_Inherits methods from its parent, [Event](Web-API-Event--dafe6b375e.md)_.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent)

## See also

- [Using CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- Animation-related CSS properties and at-rules: [animation](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md), [animation-composition](../web-css/Web-CSS-Reference-Properties-animation-composition--95960b16eb.md), [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-direction](../web-css/Web-CSS-Reference-Properties-animation-direction--821971ca7e.md), [animation-duration](../web-css/Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-fill-mode](../web-css/Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md), [animation-iteration-count](../web-css/Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md), [animation-name](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md), [animation-play-state](../web-css/Web-CSS-Reference-Properties-animation-play-state--632355d19f.md), [animation-timing-function](../web-css/Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md), [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md).
