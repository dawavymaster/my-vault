---
title: 'MDN — Element: animationcancel event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/animationcancel_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7efed365ed89934172ca7075b1b85099ce2e0dbd9779bdcc6102a3830f42e9b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 176
---

# MDN — Element: animationcancel event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [CSS animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [`animation-name` CSS property](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationcancel_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/animationcancel_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/animationcancel_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.Element.animationcancel_event`

## Reference text

The **`animationcancel`** event is fired when a [CSS Animation](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md) unexpectedly aborts. In other words, any time it stops running without sending an [animationend](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event) event. This might happen when the [animation-name](../web-css/Web-CSS-Reference-Properties-animation-name--ab72a78739.md) is changed such that the animation is removed, or when the animating node is hidden using CSS. Therefore, either directly or because any of its containing nodes are hidden.

An event handler for this event can be added by setting the `onanimationcancel` property, or using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md).

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("animationcancel", (event) => { })

onanimationcancel = (event) => { }
```

## Event type

An [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationcancel_event)

## Examples

This code gets an element that's currently being animated and adds a listener to the `animationcancel` event. It then sets the element's [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to `none`, which will trigger the `animationcancel` event.

```js
const animated = document.querySelector(".animated");

animated.addEventListener("animationcancel", () => {
  console.log("Animation canceled");
});

animated.style.display = "none";
```

The same, but using the `onanimationcancel` property instead of `addEventListener()`:

```js
const animated = document.querySelector(".animated");
animated.onanimationcancel = () => {
  console.log("Animation canceled");
};

animated.style.display = "none";
```

### Live example

#### HTML

```html
<div class="animation-example">
  <div class="container">
    <p class="animation">You chose a cold night to visit our planet.</p>
  </div>
  <button class="activate" type="button">Activate animation</button>
  <div class="event-log"></div>
</div>
```

#### CSS

```css
.container {
  height: 3rem;
}

.event-log {
  width: 25rem;
  height: 2rem;
  border: 1px solid black;
  margin: 0.2rem;
  padding: 0.2rem;
}

.animation.active {
  animation-duration: 2s;
  animation-name: slide-in;
  animation-iteration-count: 2;
}

@keyframes slide-in {
  from {
    transform: translateX(100%) scaleX(3);
  }
  to {
    transform: translateX(0) scaleX(1);
  }
}
```

#### JavaScript

```js
const animation = document.querySelector("p.animation");
const animationEventLog = document.querySelector(
  ".animation-example>.event-log",
);
const applyAnimation = document.querySelector(
  ".animation-example>button.activate",
);
let iterationCount = 0;

animation.addEventListener("animationstart", () => {
  animationEventLog.textContent = `${animationEventLog.textContent}'animation started' `;
});

animation.addEventListener("animationiteration", () => {
  iterationCount++;
  animationEventLog.textContent = `${animationEventLog.textContent}'animation iterations: ${iterationCount}' `;
});

animation.addEventListener("animationend", () => {
  animationEventLog.textContent = `${animationEventLog.textContent}'animation ended'`;
  animation.classList.remove("active");
  applyAnimation.textContent = "Activate animation";
});

animation.addEventListener("animationcancel", () => {
  animationEventLog.textContent = `${animationEventLog.textContent}'animation canceled'`;
});

applyAnimation.addEventListener("click", () => {
  animation.classList.toggle("active");
  animationEventLog.textContent = "";
  iterationCount = 0;
  const active = animation.classList.contains("active");
  applyAnimation.textContent = active
    ? "Cancel animation"
    : "Activate animation";
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationcancel_event)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationcancel_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationcancel_event)

## See also

- [CSS Animations](../web-css/Web-CSS-Guides-Animations--e40e6db0ad.md)
- [Using CSS Animations](../web-css/Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [AnimationEvent](Web-API-AnimationEvent--b6f27cb49f.md)
- Related events: [animationstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationstart_event), [animationend](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationend_event), [animationiteration](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationiteration_event)
