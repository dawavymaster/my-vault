---
title: MDN — CSS animations
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87af9390b8837593dc1c5fa4e8123fd9bac9c57757dad83adeaf46656bc55a9e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 458
---

# MDN — CSS animations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Intrinsic size](../glossary/Glossary-Intrinsic_Size--27e9e83334.md) · [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) · [CSSKeyframesRule](../web-api/Web-API-CSSKeyframesRule--3942b02b0d.md) · [Canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md) · [Element: animationcancel event](../web-api/Web-API-Element-animationcancel_event--0fea83ee35.md) · [SVGAnimationElement](../web-api/Web-API-SVGAnimationElement--167c4c221b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/animations/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/animations/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `['https://drafts.csswg.org/css-animations-2/', 'https://drafts.csswg.org/css-animations/']`

## Reference text

The **CSS animations** module lets you animate the values of CSS properties, such as background-position and transform, over time by using keyframes. Each keyframe describes how the animated element should render at a given time during the animation sequence. You can use the properties in the animations module to control the duration, number of repetitions, delayed start, and other aspects of an animation.

## Animations in action

To view the animation in the box below, click the checkbox 'Play the animation' or hover the cursor over the box. When the animation is active, the cloud at the top changes shape, snowflakes fall, and the snow level at the bottom rises. To pause the animation, uncheck the checkbox or move your cursor away from the box.

```html hidden live-sample___animation
<!-- See aria-label: https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA/Reference/Attributes/aria-label -->
<input
  type="checkbox"
  id="animate"
  aria-label="Toggle the play state of the animation" />
<label for="animate">the animation</label>
<div class="root">
  <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i
  ><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i
  ><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i
  ><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i
  ><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>
  <div class="cloud"></div>
  <div class="ground"></div>
</div>
```

```css hidden live-sample___animation
i {
  display: inline-block;
  height: 16px;
  width: 16px;
  border-radius: 50%;
  animation: falling 3s linear 0s infinite backwards;
  /* Snowflakes are made with CSS linear gradients (https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Images/Using_gradients) */
  background-image:
    linear-gradient(180deg, transparent 40%, white 40% 60%, transparent 60%),
    linear-gradient(90deg, transparent 40%, white 40% 60%, transparent 60%),
    linear-gradient(45deg, transparent 43%, white 43% 57%, transparent 57%),
    linear-gradient(135deg, transparent 43%, white 43% 57%, transparent 57%);
}
i:nth-of-type(4n) {
  /* Using tree structural pseudo-classes to create randomness - https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:nth-of-type */
  height: 30px;
  width: 30px;
  transform-origin: right -30px;
}
i:nth-of-type(4n + 1) {
  height: 24px;
  width: 24px;
  transform-origin: left 30px;
}
i:nth-of-type(4n + 2) {
  height: 10px;
  width: 10px;
  transform-origin: -30px 0;
}
i:nth-of-type(4n + 3) {
  height: 40px;
  width: 40px;
  transform-origin: -50px 0;
}
i:nth-of-type(4n) {
  animation-duration: 5.3s;
  animation-iteration-count: 12;
  transform-origin: -10px -20px;
}
i:nth-of-type(4n + 1) {
  animation-duration: 3.1s;
  animation-iteration-count: 20;
  transform-origin: 10px -20px;
}
i:nth-of-type(4n + 2) {
  animation-duration: 1.7s;
  animation-iteration-count: 35;
  transform-origin: right -20px;
}
i:nth-of-type(3n) {
  animation-delay: 2.3s;
}
i:nth-of-type(3n + 1) {
  animation-delay: 1.5s;
}
i:nth-of-type(3n + 2) {
  animation-delay: 3.4s;
}
i:nth-of-type(5n) {
  animation-timing-function: ease-in-out;
}
i:nth-of-type(5n + 1) {
  animation-timing-function: ease-out;
}
i:nth-of-type(5n + 2) {
  animation-timing-function: ease;
}
i:nth-of-type(5n + 3) {
  animation-timing-function: ease-in;
}
i:nth-of-type(5n + 4) {
  animation-timing-function: linear;
}
i:nth-of-type(11n) {
  animation-timing-function: cubic-bezier(0.2, 0.3, 0.8, 0.9);
}
i:nth-of-type(7n) {
  opacity: 0.5;
}
i:nth-of-type(7n + 2) {
  opacity: 0.3;
}
i:nth-of-type(7n + 4) {
  opacity: 0.7;
}
i:nth-of-type(7n + 6) {
  opacity: 0.6;
  animation-timing-function: ease-in;
  transform-origin: left 10px;
}
i:nth-of-type(7n + 1) {
  opacity: 0.8;
}

.root {
  height: 580px;
  background-color: skyblue;
  border: 1px solid darkgrey;
  position: relative;
  overflow: hidden;
}
.ground,
.cloud {
  position: absolute;
  top: 0;
  right: 0;
  left: 0;
  background-repeat: no-repeat;
}
.cloud {
  width: 100%;
  height: 150px;
  background: white;
  border-radius: 0 0 90px 33% / 0 0 45px 50px;
  box-shadow:
    5px 15px 15px white,
    -5px 15px 15px white,
    0 20px 20px rgb(125 125 125 / 0.5);
  animation:
    clouds ease 5s alternate infinite 0.2s,
    wind ease-out 4s alternate infinite;
}
.ground {
  bottom: 0;
  background-image: linear-gradient(to top, white 97%, 99%, #bbbbbb 100%);
  background-position: center 580px;
  animation: snowfall linear 300s forwards;
  border: 1px solid grey;
  /* Put the ground into a 3D rendering context (because the snow flakes are in a 3d rendering context) */
  transform: translate3d(0, 0, 0);
}

@keyframes snowfall {
  from {
    background-position: center 580px;
  }
  to {
    background-position: center 280px;
  }
}

@keyframes clouds {
  from {
    border-radius: 0 0 90px 33% / 0 0 45px 50px;
  }
  to {
    border-radius: 0 0 40px 50% / 0 0 55px 80px;
  }
}

@keyframes wind {
  from {
    height: 150px;
  }
  to {
    height: 100px;
  }
}

@keyframes falling {
  from {
    transform: translate(0, -50px) rotate(0deg) scale(0.9, 0.9);
  }
  to {
    transform: translate(30px, 600px) rotate(360deg) scale(1.1, 1.1);
  }
}

/* By default, the animations are paused. */
i,
div[class] {
  animation-play-state: paused;
}
/* When the div is hovered, the animation plays. Also,
when the input is checked, the animation coming after the checked checkbox plays */
div:hover *,
input:checked ~ div * {
  animation-play-state: running;
}

/* Change the content of the label that comes right after the input. Included aria-label on the label to improve accessibility. */
input + label::before {
  content: "Play ";
}
input:checked + label::before {
  content: "Pause ";
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations)

This sample animation uses [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md) to make the flakes fall repeatedly, [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md) to make the cloud move back and forth, [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md) to raise the snow level in response to the cloud movement, and [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md) to pause the animation.

Click "Play" in the example above to see or edit the code for the animation in the MDN Playground.

## Reference

### Properties

- [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) shorthand
- [animation-composition](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md)
- [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md)
- [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md)
- [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md)
- [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md)
- [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md)
- [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)
- [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md)
- [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md)
- [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)

### At-rules and descriptors

- [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md)
- [`<keyframe-selector>`](Web-CSS-Reference-Selectors-Keyframe_selectors--11635bdc40.md)

### Events

All animations, even those with 0 seconds duration, throw animation events.

- [animationstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationstart_event)
- [animationend](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event)
- [animationcancel](../web-api/Web-API-Element-animationcancel_event--0fea83ee35.md)
- [animationiteration](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationiteration_event)

### Interfaces

- [Web Animations API](../web-api/Web-API-Web_Animations_API--b6261b54ec.md)
- [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md)
- [CSSAnimation](https://developer.mozilla.org/en-US/docs/Web/API/CSSAnimation)
- [CSSKeyframeRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeyframeRule)
- [CSSKeyframesRule](../web-api/Web-API-CSSKeyframesRule--3942b02b0d.md)

## Guides

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
  - : Step-by-step tutorial on how to create animations using CSS. This article describes the animation-related CSS properties and at-rule and how they interact with each other.
- [Animatable CSS properties](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md)
  - : Overview of how different CSS properties can be animated, including their animation types and interpolation methods.
- [Using the Web Animations API](../web-api/Web-API-Web_Animations_API-Using_the_Web_Animations_API--4500059bad.md)
  - : Common animation requirements that can be solved with a few lines of JavaScript.

## Related concepts

- [CSS animation triggers](Web-CSS-Guides-Animation_triggers--dff6be24ba.md) module
  - [animation-trigger](Web-CSS-Reference-Properties-animation-trigger--6d11e8831d.md)
  - [timeline-trigger](Web-CSS-Reference-Properties-timeline-trigger--577a34f692.md) shorthand
  - [timeline-trigger-activation-range](Web-CSS-Reference-Properties-timeline-trigger-activation-range--c074713b2c.md) shorthand
    - [timeline-trigger-activation-range-end](Web-CSS-Reference-Properties-timeline-trigger-activation-range-en--28b93db090.md)
    - [timeline-trigger-activation-range-start](Web-CSS-Reference-Properties-timeline-trigger-activation-range-st--74ba35db3c.md)
  - [timeline-trigger-active-range](Web-CSS-Reference-Properties-timeline-trigger-active-range--a0fdc045ba.md) shorthand
    - [timeline-trigger-active-range-end](Web-CSS-Reference-Properties-timeline-trigger-active-range-end--f8fd25557a.md)
    - [timeline-trigger-active-range-start](Web-CSS-Reference-Properties-timeline-trigger-active-range-start--bd66cdcd03.md)
  - [timeline-trigger-name](Web-CSS-Reference-Properties-timeline-trigger-name--b2b13c8b30.md)
  - [timeline-trigger-source](Web-CSS-Reference-Properties-timeline-trigger-source--ae60c6272a.md)
  - [trigger-scope](Web-CSS-Reference-Properties-trigger-scope--7fd2e947ce.md)
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
  - [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md) shorthand
    - [animation-range-end](Web-CSS-Reference-Properties-animation-range-end--8f7d069d9b.md)
    - [animation-range-start](Web-CSS-Reference-Properties-animation-range-start--d9eab1ea60.md)
  - [scroll-timeline](Web-CSS-Reference-Properties-scroll-timeline--0919e717cb.md) shorthand
    - [scroll-timeline-axis](Web-CSS-Reference-Properties-scroll-timeline-axis--00f7f7c392.md)
    - [scroll-timeline-name](Web-CSS-Reference-Properties-scroll-timeline-name--2ad48f4c2c.md)
  - [timeline-scope](Web-CSS-Reference-Properties-timeline-scope--32dc8db018.md)
  - [view-timeline](Web-CSS-Reference-Properties-view-timeline--5a332c60f7.md) shorthand
    - [view-timeline-axis](Web-CSS-Reference-Properties-view-timeline-axis--b41e8b938b.md)
    - [view-timeline-inset](Web-CSS-Reference-Properties-view-timeline-inset--35bc0095a2.md)
    - [view-timeline-name](Web-CSS-Reference-Properties-view-timeline-name--44cf5d55f6.md)
- [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) CSS property
- [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) data type
- [`prefers-reduced-motion`](Web-CSS-Reference-At-rules--media-prefers-reduced-motion--ced208205c.md) media query
- [Bezier curve](https://developer.mozilla.org/en-US/docs/Glossary/Bezier%20curve) glossary term

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations)

## See also

- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
- [CSS animation triggers](Web-CSS-Guides-Animation_triggers--dff6be24ba.md) module
- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
- The [interpolate-size](Web-CSS-Reference-Properties-interpolate-size--bb359bfec0.md) property and [calc-size()](Web-CSS-Reference-Values-calc-size--87d27cd3e2.md) function for enabling animations to and from [intrinsic size values](../glossary/Glossary-Intrinsic_Size--27e9e83334.md).
- The [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) HTML element along with [canvas API](../web-api/Web-API-Canvas_API--69725bfffc.md) and [WebGL API](../web-api/Web-API-WebGL_API--9deccaa3de.md) to draw graphics and animations.
- The [SVGAnimationElement](../web-api/Web-API-SVGAnimationElement--167c4c221b.md) interface for all the animation-related element interfaces, including [SVGAnimateElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateElement), [SVGSetElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGSetElement), [SVGAnimateColorElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateColorElement), [SVGAnimateMotionElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateMotionElement), and [SVGAnimateTransformElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateTransformElement).
