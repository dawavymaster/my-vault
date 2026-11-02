---
title: MDN — `animation-iteration-count` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dd9867b41af0011d230f280f319af535239aeb4cd7ca3abab42734f44b6392de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — `animation-iteration-count` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-composition` CSS property](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-iteration-count/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-iteration-count/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.animation-iteration-count`

## Reference text

The **`animation-iteration-count`** [CSS](Web-CSS--2f6ea8623d.md) property sets the number of times an animation sequence should be played before stopping.

It is often convenient to use the shorthand property [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) to set all animation properties at once.

[MDN InteractiveExample — CSS Demo: animation-iteration-count](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count)

```css interactive-example-choice
animation-iteration-count: 0;
```

```css interactive-example-choice
animation-iteration-count: 2;
```

```css interactive-example-choice
animation-iteration-count: 1.5;
```

```html interactive-example
<section class="flex-column" id="default-example">
  <div>Animation <span id="play-status"></span></div>
  <div id="example-element">Select a count to start!</div>
</section>
```

```css interactive-example
#example-element {
  align-items: center;
  background-color: #1766aa;
  border-radius: 50%;
  border: 5px solid #333333;
  color: white;
  display: flex;
  flex-direction: column;
  height: 150px;
  justify-content: center;
  margin: auto;
  margin-left: 0;
  width: 150px;
}

#play-status {
  font-weight: bold;
}

.animating {
  animation-name: slide;
  animation-duration: 3s;
  animation-timing-function: ease-in;
}

@keyframes slide {
  from {
    background-color: orange;
    color: black;
    margin-left: 0;
  }
  to {
    background-color: orange;
    color: black;
    margin-left: 80%;
  }
}
```

```js interactive-example
const el = document.getElementById("example-element");
const status = document.getElementById("play-status");

function update() {
  status.textContent = "delaying";
  el.className = "";
  window.requestAnimationFrame(() => {
    window.requestAnimationFrame(() => {
      el.className = "animating";
    });
  });
}

el.addEventListener("animationstart", () => {
  status.textContent = "playing";
});

el.addEventListener("animationend", () => {
  status.textContent = "finished";
});

const observer = new MutationObserver(() => {
  update();
});

observer.observe(el, {
  attributes: true,
  attributeFilter: ["style"],
});

update();
```

## Syntax

```css
/* Keyword value */
animation-iteration-count: infinite;

/* <number> values */
animation-iteration-count: 3;
animation-iteration-count: 2.4;

/* Multiple values */
animation-iteration-count: 2, 0, infinite;

/* Global values */
animation-iteration-count: inherit;
animation-iteration-count: initial;
animation-iteration-count: revert;
animation-iteration-count: revert-layer;
animation-iteration-count: unset;
```

### Values

This property is specified as one or more comma-separated values:

- `infinite`
  - : The animation will repeat forever.
- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : The number of times the animation will repeat; this is `1` by default. You may specify non-integer values to play part of an animation cycle: for example, `0.5` will play half of the animation cycle. Negative values are invalid.

> [!NOTE]
> When you specify multiple comma-separated values on an `animation-*` property, they are applied to the animations in the order in which the [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)s appear. For situations where the number of animations and `animation-*` property values do not match, see [Setting multiple animation property values](Web-CSS-Guides-Animations-Using--529aa3a3f6.md).

> [!NOTE]
> When creating [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md), specifying an `animation-iteration-count` causes the animation to repeat that number of times over the course of the timeline's progression. If an `animation-iteration-count` is not provided, the animation will only occur once. `infinite` is a valid value for scroll-driven animations, but it results in an animation that doesn't work.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count)

## Examples

### Setting iteration count

This animation will run 10 times.

#### HTML

```html
<div class="box"></div>
```

#### CSS

```css
.box {
  background-color: rebeccapurple;
  border-radius: 10px;
  width: 100px;
  height: 100px;
}

.box:hover {
  animation-name: rotate;
  animation-duration: 0.7s;
  animation-iteration-count: 10;
}

@keyframes rotate {
  0% {
    transform: rotate(0);
  }
  100% {
    transform: rotate(360deg);
  }
}
```

#### Result

Hover over the rectangle to start the animation.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count)

See [CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-iteration-count)

## See also

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- JavaScript [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) API
- Other related animation properties: [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md), [animation-composition](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md), [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md), [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md), [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md), [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md), [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md), [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)
