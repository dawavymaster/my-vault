---
title: 'MDN — AnimationEffect: getComputedTiming() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getComputedTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c73f07c0fb409bae9b9ecd060193b4d19dcab87757ebc8c8a1650580ca05b7fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 313
---

# MDN — AnimationEffect: getComputedTiming() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: currentTime property](Web-API-Animation-currentTime--c3b2df2fa9.md) · [AnimationEffect: getTiming() method](Web-API-AnimationEffect-getTiming--4eb87e64d7.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [`<easing-function>` CSS type](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) · [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getComputedTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationeffect/getcomputedtiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/animationeffect/getcomputedtiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AnimationEffect.getComputedTiming`

## Reference text

The `getComputedTiming()` method of the [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect) interface returns the calculated timing properties for this animation effect.

> [!NOTE]
> These values are comparable to the computed styles of an Element returned using `window.getComputedStyle(elem)`.

## Syntax

```js-nolint
getComputedTiming()
```

### Parameters

None.

### Return value

An object which contains:

- all of the properties of the object returned by [AnimationEffect.getTiming()](Web-API-AnimationEffect-getTiming--4eb87e64d7.md), except that any `"auto"` values are replaced by computed values that may depend on the type of [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect).
- the following additional properties:
  - `endTime`
    - : A `number` indicating the end time of the effect in milliseconds from the effect's start. This is equal to `activeDuration` plus `delay` and `endDelay`.
  - `activeDuration`
    - : A `number` indicating the total duration in milliseconds of all iterations of the effect. This is equal to `duration` multiplied by `iterations` (or zero if that product would be [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)).
  - `localTime`
    - : A `number` or `null`.

      Indicates the length of time in milliseconds that the effect has run. This is equal to the [currentTime](Web-API-Animation-currentTime--c3b2df2fa9.md) of the associated animation, or `null` if the effect is not associated with an animation.

  - `progress`
    - : `null` or a `number`.

      Indicates the effect's progress through its current iteration. At the start of the `activeDuration`, this equals the fractional part of `iterationStart`.

      The value is typically between `0` and `1`, but may fall outside this range depending on the effect's [easing-function](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)'s output. For example, an easing function of `cubic-bezier(0.3, 2, 0.6, 2)` would transform the time progress of `0.5` to approximately `1.65`.

      Returns `null` if the effect isn't mid-iteration, for example because the effect is in the `delay` or `endDelay` periods, the effect is finished, or `localTime` is `null`.

  - `currentIteration`
    - : `null` or an integer `number`.

      Indicates the index of the current iteration. At the start of the `activeDuration`, this equals the integer part of `iterationStart`.

      Returns `null` whenever `progress` is `null`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getComputedTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/getComputedTiming)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect)
- [Animation](Web-API-Animation--17408d4e35.md)
