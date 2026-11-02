---
title: 'MDN — KeyframeEffect: KeyframeEffect() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/KeyframeEffect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37b9bcb3fcd707c60a5415a27888956959915dd879921f75a1d5b9a3c87cd526
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 554
---

# MDN — KeyframeEffect: KeyframeEffect() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) · [Keyframe Formats](Web-API-Web_Animations_API-Keyframe_Formats--67a851192b.md) · [`<easing-function>` CSS type](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/KeyframeEffect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyframeeffect/keyframeeffect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyframeeffect/keyframeeffect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.KeyframeEffect.KeyframeEffect`

## Reference text

The **`KeyframeEffect()`** constructor of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) returns a new [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) object instance, and also allows you to clone an existing keyframe effect object instance.

## Syntax

```js-nolint
new KeyframeEffect(target, keyframes)
new KeyframeEffect(target, keyframes, options)
new KeyframeEffect(sourceKeyFrames)
```

### Parameters

The multi-argument constructor (see above) creates a completely new [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) object instance. Its parameters are:

- `target`
  - : The DOM element to be animated, or `null`.
- `keyframes`
  - : A [keyframes object](Web-API-Web_Animations_API-Keyframe_Formats--67a851192b.md) or `null`.
- `options` *[optional]*
  - : Either an integer representing the animation's duration (in milliseconds), or an object containing one or more of the following:
    - `delay` *[optional]*
      - : The number of milliseconds to delay the start of the animation. Defaults to 0.
    - `direction` *[optional]*
      - : Whether the animation runs forwards (`normal`), backwards (`reverse`), switches direction after each iteration (`alternate`), or runs backwards and switches direction after each iteration (`alternate-reverse`). Defaults to `"normal"`.
    - `duration` *[optional]*
      - : The number of milliseconds each iteration of the animation takes to complete. Defaults to 0. Although this is technically optional, keep in mind that your animation will not run if this value is 0.
    - `easing` *[optional]*
      - : The rate of the animation's change over time. Accepts an [easing-function](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md), such as `"linear"`, `"ease-in"`, `"step-end"`, or `"cubic-bezier(0.42, 0, 0.58, 1)"`. Defaults to `"linear"`.
    - `endDelay` *[optional]*
      - : The number of milliseconds to delay after the end of an animation. This is primarily of use when sequencing animations based on the end time of another animation. Defaults to 0.
    - `fill` *[optional]*
      - : Dictates whether the animation's effects should be reflected by the element(s) prior to playing (`"backwards"`), retained after the animation has completed playing (`"forwards"`), or `both`. Defaults to `"none"`.
    - `iterationStart` *[optional]*
      - : Describes at what point in the iteration the animation should start. 0.5 would indicate starting halfway through the first iteration for example, and with this value set, an animation with 2 iterations would end halfway through a third iteration. Defaults to 0.0.
    - `iterations` *[optional]*
      - : The number of times the animation should repeat. Defaults to `1`, and can also take a value of [Infinity](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Infinity) to make it repeat for as long as the element exists.
    - `composite` *[optional]*
      - : Determines how values are combined between this animation and other, separate
        animations that do not specify their own specific composite operation. Defaults to
        `replace`.
        - `add` dictates an additive effect, where each successive iteration
          builds on the last. For instance with `transform`, a
          `translateX(-200px)` would not override an earlier
          `rotate(20deg)` value but result in
          `translateX(-200px) rotate(20deg)`.
        - `accumulate` is similar but a little smarter: `blur(2)`
          and `blur(5)` become `blur(7)`, not
          `blur(2) blur(5)`.
        - `replace` overwrites the previous value with the new one.

    - `iterationComposite` *[optional]*
      - : Determines how values build from iteration to iteration in this animation. Can be
        set to `accumulate` or `replace` (see above). Defaults
        to `replace`.
    - `pseudoElement` *[optional]*
      - : A `string` containing a [pseudo-element](https://developer.mozilla.org/en-US/docs/Web/CSS/pseudo-elements) selector, such as `"::before"`. If present, the effect is applied to the selected pseudo-element of `target`, rather than to `target` itself.

The single argument constructor (see above) creates a clone of an existing [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) object instance. Its parameter is as follows:

- `sourceKeyFrames`
  - : A [KeyframeEffect](Web-API-KeyframeEffect--7b819aad49.md) object that you want to clone.

## Examples

In the following example, the KeyframeEffect constructor is used to create a set of keyframes that dictate how the emoji should roll on the floor:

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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/KeyframeEffect)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/KeyframeEffect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/KeyframeEffect)

## See also

- [KeyframeEffect Interface](Web-API-KeyframeEffect--7b819aad49.md)
- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation](Web-API-Animation--17408d4e35.md)
