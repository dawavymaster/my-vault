---
title: 'MDN — AnimationEffect: getTiming() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 20942fb311adaa48f02299fd63052b32567d1d340350dd524c1c88d04e5ae463
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 347
---

# MDN — AnimationEffect: getTiming() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEffect: getComputedTiming() method](Web-API-AnimationEffect-getComputedTiming--97185343eb.md) · [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [`animation-delay` CSS property](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) · [`animation-direction` CSS property](../web-css/Web-CSS-Reference-Properties-animation-direction--821971ca7e.md) · [`animation-duration` CSS property](../web-css/Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationeffect/gettiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationeffect/gettiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AnimationEffect.getTiming`

## Reference text

The `AnimationEffect.getTiming()` method of the [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect) interface returns an object containing the timing properties for the Animation Effect.

> [!NOTE]
> Several of the timing properties returned by `getTiming()` may take on the placeholder value `"auto"`. To obtain resolved values for use in timing computations, instead use [AnimationEffect.getComputedTiming()](Web-API-AnimationEffect-getComputedTiming--97185343eb.md).
>
> In the future, `"auto"` or similar values might be added to the types of more timing properties, and new types of [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect) might resolve `"auto"` to different values.

## Syntax

```js-nolint
getTiming()
```

### Parameters

None.

### Return value

An object containing the following properties:

- `delay`
  - : The `number` of milliseconds of delay before the start of the effect.

    (See also [animation-delay](../web-css/Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md).)

- `direction`
  - : `"normal"`, `"reverse"`, `"alternate"`, or `"alternate-reverse"`.

    Indicates whether the effect runs forwards (`"normal"`), backwards (`"reverse"`), switches direction
    after each iteration (`"alternate"`), or runs backwards and switches direction after each iteration
    (`"alternate-reverse"`).

    (See also [animation-direction](../web-css/Web-CSS-Reference-Properties-animation-direction--821971ca7e.md).)

- `duration`
  - : A `number` of milliseconds or the `string` `"auto"`.

    Indicates the time one iteration of the animation takes to complete.

    The meaning of `"auto"` may differ depending on the type of effect; for [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md), `"auto"` is the same as `0`.

    (See also [animation-duration](../web-css/Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md).)

- `easing`
  - : A `string` representing an [easing-function](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) describing the rate of change of the effect over time.

    (See also [animation-timing-function](../web-css/Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md).)

- `endDelay`
  - : The `number` of milliseconds of delay after the end of the effect.

    This is primarily of use when sequencing animations based on the end time of another animation.

- `fill`
  - : `"none"`, `"forwards"`, `"backwards"`, `"both"`, or `"auto"`.

    Indicates whether the effect is reflected by its target(s) prior to playing
    (`"backwards"`), retained after the effect has completed (`"forwards"`), `"both"`, or
    neither (`"none"`).

    The meaning of `"auto"` may differ depending on the type of effect; for
    [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md), `"auto"` is the same as `"none"`.

    (See also [animation-fill-mode](../web-css/Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md).)

- `iterations`
  - : The `number` of times the effect will repeat. A value of [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) indicates that
    the effect repeats indefinitely.

    (See also [animation-iteration-count](../web-css/Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md).)

- `iterationStart`
  - : A `number` indicating at what point in the iteration the effect starts. For example, an effect with
    an `iterationStart` of 0.5 and 2 `iterations` would start halfway through its first iteration
    and end halfway through a third iteration.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getTiming)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect)
