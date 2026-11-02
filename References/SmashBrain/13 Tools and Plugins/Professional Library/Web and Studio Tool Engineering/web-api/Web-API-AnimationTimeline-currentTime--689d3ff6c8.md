---
title: 'MDN — AnimationTimeline: currentTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline/currentTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e7e18ff76a4e3550c8eee2a4ba49247bc0d30f544ff6b2323d34df76e678db20
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 282
---

# MDN — AnimationTimeline: currentTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline/currentTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationtimeline/currenttime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationtimeline/currenttime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.AnimationTimeline.currentTime`

## Reference text

The **`currentTime`** read-only property of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)'s [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline) interface returns the timeline's current time in milliseconds, or `null` if the timeline is inactive.

## Value

A number representing the timeline's current time in milliseconds, or `null` if the timeline is inactive.

## Reduced time precision

To offer protection against timing attacks and [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md), the precision of `animationTimeline.currentTime` may be reduced depending on browser settings.

The current time normally advances with animation frames. Reading the property repeatedly while a script runs does not provide a continuously updating clock.

For a [DocumentTimeline](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline), the current time is calculated by subtracting the [originTime](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline/DocumentTimeline) offset, which can be supplied by script, from the browser's animation clock.

In Chrome, the rounding interval for the animation clock during rendering updates is 0.1 ms, or 0.005 ms in cross-origin-isolated contexts. The browser does not apply additional timer rounding after subtracting `originTime`.

In Safari, the rounding interval for the animation clock is 1 ms, or 0.02 ms in cross-origin-isolated contexts. After subtracting `originTime`, the browser rounds the returned value to 0.001 ms, the resolution used to represent animation times.

In Firefox, after subtracting `originTime`, the browser rounds the returned value to 0.02 ms by default, including in cross-origin-isolated contexts. If `privacy.resistFingerprinting` is enabled, the rounding interval is 16.667 ms or the interval configured by `privacy.resistFingerprinting.reduceTimerPrecision.microseconds`, whichever is larger.

For example, these are possible values in Firefox:

```js
// Reduced time precision (0.02 ms) with default settings
animationTimeline.currentTime;
// Might be:
// 23.4
// 24.18
// 25.5
// …

// Reduced time precision with `privacy.resistFingerprinting` enabled
animationTimeline.currentTime;
// Might be:
// 50.001
// 66.668
// 83.335
// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline/currentTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline/currentTime)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [AnimationTimeline](https://developer.mozilla.org/en-US/docs/Web/API/AnimationTimeline)
- [DocumentTimeline](https://developer.mozilla.org/en-US/docs/Web/API/DocumentTimeline) inherits this property
- [Document.timeline](https://developer.mozilla.org/en-US/docs/Web/API/Document/timeline) returns a timeline object which inherits this property
