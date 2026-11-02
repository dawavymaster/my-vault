---
title: 'MDN — SVGAnimationElement: getStartTime() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/getStartTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 231dfd3c042d4dc5f8cb07628c703928eae20e478b59c3d0c8608faa93cc4690
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — SVGAnimationElement: getStartTime() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [SVGAnimationElement](Web-API-SVGAnimationElement--167c4c221b.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [begin](../web-svg/Web-SVG-Reference-Attribute-begin--4ced0038db.md) · [<animate>](../web-svg/Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](../web-svg/Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/getStartTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimationelement/getstarttime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimationelement/getstarttime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.SVGAnimationElement.getStartTime`

## Reference text

The [SVGAnimationElement](Web-API-SVGAnimationElement--167c4c221b.md) method `getStartTime()` returns a float representing the start time, in seconds, for this animation element's current interval, if it exists, regardless of whether the interval has begun yet.

The start time returned by `getStartTime()` is measured in seconds relative to the time container's time zero.

Time zero refers to the moment when the time container begins its timeline. It acts as the starting reference point for all animations within that container.

A time container is an element or context that defines a local timeline for one or more animations. Animations inside the time container are measured relative to its timeline. If a time container is delayed, paused, or manipulated, all animations within it adjust accordingly.

This property reflects the [begin](../web-svg/Web-SVG-Reference-Attribute-begin--4ced0038db.md) attribute of the [animate](../web-svg/Web-SVG-Reference-Element-animate--d9c99ed604.md), [animateMotion](../web-svg/Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md) or [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform) element.

## Syntax

```js-nolint
getStartTime()
```

### Parameters

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Return value

A float.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `SVGAnimationElement` has no current interval. This happens when the animation element's [begin](../web-svg/Web-SVG-Reference-Attribute-begin--4ced0038db.md) time has not been reached or defined, thus the `getStartTime()` method cannot determine a valid start time. An example can be when the animation is set to start at `begin="click"`, but the user has not yet clicked to trigger it.

## Examples

This example demonstrates how `begin="3s"` attribute makes the animation start 3 seconds after the time container's timeline begins.

```html
<svg width="200" height="200" viewBox="0 0 200 200">
  <circle cx="50" cy="50" r="20" fill="rebeccapurple">
    <animate attributeName="cx" from="50" to="150" dur="5s" begin="3s" />
  </circle>
</svg>
```

```js
const animationElement = document.querySelector("animate");

const startTime = animationElement.getStartTime();
console.log(
  `The animation starts at: ${startTime} seconds relative to the time container's timeline`,
); // Output: 3
```

The `getStartTime()` method returns `3.0` because that is the time relative to the time container's time zero.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/getStartTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/getStartTime)
