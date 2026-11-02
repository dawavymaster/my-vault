---
title: 'MDN — AnimationEvent: AnimationEvent() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/AnimationEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b1aebe8c27b432d98298874aced7f7ca9ce9096b27879694264f4db84d3610f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — AnimationEvent: AnimationEvent() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md) · [Using CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [`@keyframes` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation` CSS property](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-delay` CSS property](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) · [`animation-direction` CSS property](../web-css/Web-CSS-Reference-Properties-animation-direction--821971ca7e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/AnimationEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationevent/animationevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationevent/animationevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.AnimationEvent.AnimationEvent`

## Reference text

The **`AnimationEvent()`** constructor returns a new [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md) object, representing an event in relation with an animation.

## Syntax

```js-nolint
new AnimationEvent(type)
new AnimationEvent(type, options)
```

### Parameters

- `type`
  - : A string with the name of the type of the `AnimationEvent`.
    It is case-sensitive and browsers set it to `animationstart`, `animationend`, or `animationiteration`.
- `options` *[optional]*
  - : An object that, _in addition of the properties defined in [Event()](https://developer.mozilla.org/en-US/docs/Web/API/Event/Event)_, has the following properties:
    - `animation` *[optional]*
      - : A [CSSAnimation](https://developer.mozilla.org/en-US/docs/Web/API/CSSAnimation) containing the animation associated with the event.
        It defaults to `null`.
    - `animationName` *[optional]*
      - : A string containing the value of the [animation-name](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md) CSS property associated with the transition. It defaults to `""`.
    - `elapsedTime` *[optional]*
      - : A `float` giving the amount of time the animation has been running, in seconds, when this event fired, excluding any time the animation was paused.
        For an `animationstart` event, `elapsedTime` is `0.0` unless there was a negative value for [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md),
        in which case the event will be fired with `elapsedTime` containing `(-1 * delay)`. It defaults to `0.0`.
    - `pseudoElement` *[optional]*
      - : A string, starting with `"::"`, containing the name of the [pseudo-element](../web-css/Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) the animation runs on. If the animation doesn't run on a pseudo-element but on the element itself, specify an empty string: `""`. It defaults to `""`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/AnimationEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEvent/AnimationEvent)

## See also

- [Using CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- Animation-related CSS properties and at-rules: [animation](../web-css/Web-CSS-Reference-Properties-animation--7e44d06d6b.md),
  [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-direction](../web-css/Web-CSS-Reference-Properties-animation-direction--821971ca7e.md),
  [animation-duration](../web-css/Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-fill-mode](../web-css/Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md),
  [animation-iteration-count](../web-css/Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md), [animation-name](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md),
  [animation-play-state](../web-css/Web-CSS-Reference-Properties-animation-play-state--632355d19f.md), [animation-timing-function](../web-css/Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md),
  [@keyframes](../web-css/Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)
- The [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md) interface it belongs to.
