---
title: MDN — KeyframeEffect
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f96c455f188ac0ff1b53fe74a8f66d00aa3c4aeba7e606d895f252b27b8001fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 258
---

# MDN — KeyframeEffect

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Animation](Web-API-Animation--17408d4e35.md) · [Animation: Animation() constructor](Web-API-Animation-Animation--caf82dd4a7.md) · [AnimationEffect: getComputedTiming() method](Web-API-AnimationEffect-getComputedTiming--97185343eb.md) · [AnimationEffect: getTiming() method](Web-API-AnimationEffect-getTiming--4eb87e64d7.md) · [KeyframeEffect: KeyframeEffect() constructor](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) · [KeyframeEffect: getKeyframes() method](Web-API-KeyframeEffect-getKeyframes--2587f2ce6c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyframeeffect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/keyframeeffect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.KeyframeEffect`

## Reference text

The **`KeyframeEffect`** interface of the [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md) lets us create sets of animatable properties and values, called **keyframes.** These can then be played using the [Animation()](Web-API-Animation-Animation--caf82dd4a7.md) constructor.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect)

## Constructor

- [KeyframeEffect()](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md)
  - : Returns a new `KeyframeEffect` object instance, and also allows you to clone an existing keyframe effect object instance.

## Instance properties

- [KeyframeEffect.target](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/target)
  - : Gets and sets the element, or originating element of the pseudo-element, being animated by this object. This may be `null` for animations that do not target a specific element or pseudo-element.
- [KeyframeEffect.pseudoElement](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/pseudoElement)
  - : Gets and sets the selector of the pseudo-element being animated by this object. This may be `null` for animations that do not target a pseudo-element.
- [KeyframeEffect.iterationComposite](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/iterationComposite)
  - : Gets and sets the iteration composite operation for resolving the property value changes of this keyframe effect.
- [KeyframeEffect.composite](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/composite)
  - : Gets and sets the composite operation property for resolving the property value changes between this and other keyframe effects.

## Instance methods

_This interface inherits some of its methods from its parent, [AnimationEffect](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect)._

- [AnimationEffect.getComputedTiming()](Web-API-AnimationEffect-getComputedTiming--97185343eb.md)
  - : Returns the calculated, current timing values for this keyframe effect.
- [KeyframeEffect.getKeyframes()](Web-API-KeyframeEffect-getKeyframes--2587f2ce6c.md)
  - : Returns the computed keyframes that make up this effect along with their computed keyframe offsets.
- [AnimationEffect.getTiming()](Web-API-AnimationEffect-getTiming--4eb87e64d7.md)
  - : Returns the object associated with the animation containing all the animation's timing values.
- [KeyframeEffect.setKeyframes()](Web-API-KeyframeEffect-setKeyframes--a8dae7c718.md)
  - : Replaces the set of keyframes that make up this effect.
- [AnimationEffect.updateTiming()](https://developer.mozilla.org/en-US/docs/Web/API/AnimationEffect/updateTiming)
  - : Updates the specified timing properties.

## Examples

In the following example, the KeyframeEffect constructor is used to create a set of keyframes that dictate how the rofl emoji should roll on the floor:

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

// play rofl animation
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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect)

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Animation](Web-API-Animation--17408d4e35.md)
