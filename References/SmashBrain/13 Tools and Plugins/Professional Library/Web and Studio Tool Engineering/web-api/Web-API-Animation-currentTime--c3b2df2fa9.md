---
title: 'MDN — Animation: currentTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Animation/currentTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 81c58aefec25f4b65b10467e3276c6a5c613c29ef5e4e6ba77a0e40d05539df3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 323
---

# MDN — Animation: currentTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: playbackRate property](Web-API-Animation-playbackRate--df62ce22f8.md) · [Animation: startTime property](Web-API-Animation-startTime--eeb7b5bf19.md) · [AnimationTimeline: currentTime property](Web-API-AnimationTimeline-currentTime--689d3ff6c8.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Animation/currentTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/currenttime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animation/currenttime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Animation.currentTime`

## Reference text

The **`Animation.currentTime`** property of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) returns and sets the current time value of the animation in milliseconds, whether running or paused.

If the animation lacks a [timeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline), is inactive, or hasn't been played yet, `currentTime`'s return value is `null`.

## Value

A number representing the current time in milliseconds, or `null` to deactivate the animation.

## Examples

In the [Drink Me/Eat Me game](https://codepen.io/rachelnabors/pen/PNYGZQ?editors=0010), Alice's height is animated so it can go from small to large or large to small. At the start of the game, her height is set between the two extremes by setting her animation's `currentTime` to half her `KeyframeEffect`'s duration:

```js
aliceChange.currentTime = aliceChange.effect.timing.duration / 2;
```

A more generic means of seeking to the 50% mark of an animation would be:

```js
animation.currentTime =
  animation.effect.getComputedTiming().delay +
  animation.effect.getComputedTiming().activeDuration / 2;
```

## Reduced time precision

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), the precision of `animation.currentTime` may be reduced depending on browser settings.

The value of this property can come from two sources: supplied by script, or calculated from [AnimationTimeline.currentTime](Web-API-AnimationTimeline-currentTime--689d3ff6c8.md), [startTime](Web-API-Animation-startTime--eeb7b5bf19.md), and [playbackRate](Web-API-Animation-playbackRate--df62ce22f8.md). The timeline's underlying clock can already be rounded before calculation; see [the timeline's reduced time precision](Web-API-AnimationTimeline-currentTime--689d3ff6c8.md) for its rounding intervals.

In Chrome, the browser does not apply additional timer rounding. In Safari, the browser rounds the returned value to 0.001 ms, the resolution used to represent animation times.

In Firefox, the browser rounds the returned value to 0.02 ms by default, including in cross-origin-isolated contexts. If `privacy.resistFingerprinting` is enabled, the rounding interval is 16.667 ms or the interval configured by `privacy.resistFingerprinting.reduceTimerPrecision.microseconds`, whichever is larger.

For example, these are possible values in Firefox:

```js
// Reduced time precision (0.02 ms) with default settings
animation.currentTime;
// Might be:
// 23.4
// 24.18
// 25.5
// …

// Reduced time precision with `privacy.resistFingerprinting` enabled
animation.currentTime;
// Might be:
// 50.001
// 66.668
// 83.335
// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/currentTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Animation/currentTime)

## See also

- [Animation](Web-API-Animation--17408d4e35.md) for other methods and properties you can use to control web page animation.
- [Animation.startTime](Web-API-Animation-startTime--eeb7b5bf19.md) for the time an animation is scheduled to start.
- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
