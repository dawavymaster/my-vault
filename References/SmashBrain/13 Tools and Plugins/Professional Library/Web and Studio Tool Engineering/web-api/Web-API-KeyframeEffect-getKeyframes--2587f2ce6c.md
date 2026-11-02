---
title: 'MDN — KeyframeEffect: getKeyframes() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/getKeyframes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb6799f863707fb031bd002761ed9ad6d11fb640be0838341d481219e2888d92
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 213
---

# MDN — KeyframeEffect: getKeyframes() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [`<easing-function>` CSS type](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/getKeyframes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyframeeffect/getkeyframes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyframeeffect/getkeyframes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.KeyframeEffect.getKeyframes`

## Reference text

The **`getKeyframes()`** method of a [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) returns an Array of the computed keyframes that make up this animation along with their computed offsets.

## Syntax

```js-nolint
getKeyframes()
```

### Parameters

None.

### Return value

Returns a sequence of objects with the following format:

- property value pairs
  - : As many property value pairs as are contained in each keyframe of the animation.
- `offset`
  - : The offset of the keyframe specified as a number between `0.0` and `1.0` inclusive or `null`. This is equivalent to specifying start and end states in percentages in CSS stylesheets using `@keyframes`. This will be `null` if the keyframe is automatically spaced.
- `computedOffset`
  - : The computed offset for this keyframe, calculated when the list of computed keyframes was produced. Unlike **`offset`,** above, the **`computedOffset`** is never `null`.
- `easing`
  - : The [easing function](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) used from this keyframe until the next keyframe in the series.
- `composite`
  - : The [KeyframeEffect.composite](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/composite) operation used to combine the values specified in this keyframe with the underlying value. This will be absent if the composite operation specified on the effect is being used.

## Examples

In the following example, we can inspect the rolling animation to see its keyframes using the `getKeyframes()` method:

```js
const emoji = document.querySelector("div"); // element to animate

const rollingKeyframes = new KeyframeEffect(
  emoji,
  [
    { transform: "translateX(0) rotate(0)" }, // keyframe
    { transform: "translateX(200px) rotate(1.3turn)" }, // keyframe
  ],
  {
    // keyframe options
    duration: 2000,
    direction: "alternate",
    easing: "ease-in-out",
    iterations: "Infinity",
  },
);

const rollingAnimation = new Animation(rollingKeyframes, document.timeline);
rollingAnimation.play();

// Array [ {…}, {…} ]
console.log(rollingAnimation.effect.getKeyframes());
```

```html
<div>🤣</div>
```

```css hidden
body {
  box-shadow: 0 5px 5px pink;
}

div {
  width: fit-content;
  margin-left: calc(50% - 132px);
  font-size: 64px;
  user-select: none;
  margin-top: 1rem;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/getKeyframes)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/getKeyframes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/getKeyframes)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- Method of [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) objects.
