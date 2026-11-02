---
title: MDN — `animation-fill-mode` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e30072aa94ad53f68f9e6ddfd47a73157cddc671edfa17abea8a7de29bb7d3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
---

# MDN — `animation-fill-mode` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-fill-mode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-fill-mode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.animation-fill-mode`

## Reference text

The **`animation-fill-mode`** [CSS](Web-CSS--2f6ea8623d.md) property sets how a CSS animation applies styles to its target before and after its execution.

It is often convenient to use the shorthand property [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) to set all animation properties at once.

[MDN InteractiveExample — CSS Demo: animation-fill-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode)

```css interactive-example-choice
animation-fill-mode: none;
animation-delay: 1s;
```

```css interactive-example-choice
animation-fill-mode: forwards;
animation-delay: 1s;
```

```css interactive-example-choice
animation-fill-mode: backwards;
animation-delay: 1s;
```

```css interactive-example-choice
animation-fill-mode: both;
animation-delay: 1s;
```

```html interactive-example
<section class="flex-column" id="default-example">
  <div>Animation <span id="play-status"></span></div>
  <div id="example-element">Select a mode to start!</div>
</section>
```

```css interactive-example
#example-element {
  background-color: #1766aa;
  color: white;
  margin: auto;
  margin-left: 0;
  border: 5px solid #333333;
  width: 150px;
  height: 150px;
  border-radius: 50%;

  display: flex;
  justify-content: center;
  align-items: center;
  flex-direction: column;
}

#play-status {
  font-weight: bold;
}

.animating {
  animation: slide 1s ease-in 1;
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
/* Single animation */
animation-fill-mode: none;
animation-fill-mode: forwards;
animation-fill-mode: backwards;
animation-fill-mode: both;

/* Multiple animations */
animation-fill-mode: none, backwards;
animation-fill-mode: both, forwards, none;

/* Global values */
animation-fill-mode: inherit;
animation-fill-mode: initial;
animation-fill-mode: revert;
animation-fill-mode: revert-layer;
animation-fill-mode: unset;
```

### Values

This property is specified as a comma-separated list of the following keyword values:

- `none`
  - : The animation will not apply any styles to the target when it's not executing. The element will instead be displayed using any other CSS rules applied to it. This is the default value.
- `forwards`
  - : The target will retain the computed values set by the last [keyframe](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) encountered during execution. The last keyframe depends on the value of [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md) and [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md):

    | `animation-direction` | `animation-iteration-count` | last keyframe encountered |
    | --------------------- | --------------------------- | ------------------------- |
    | `normal`              | even or odd                 | `100%` or `to`            |
    | `reverse`             | even or odd                 | `0%` or `from`            |
    | `alternate`           | even                        | `0%` or `from`            |
    | `alternate`           | odd                         | `100%` or `to`            |
    | `alternate-reverse`   | even                        | `100%` or `to`            |
    | `alternate-reverse`   | odd                         | `0%` or `from`            |

    Animated properties behave as if included in a set [will-change](Web-CSS-Reference-Properties-will-change--12f5db4229.md) property value. If a new stacking context was created during the animation, the target element retains the stacking context after the animation has finished.

- `backwards`
  - : The animation will apply the values defined in the first relevant [keyframe](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) as soon as it is applied to the target, and retain this during the [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md) period. The first relevant keyframe depends on the value of [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md):

    | `animation-direction`            | first relevant keyframe |
    | -------------------------------- | ----------------------- |
    | `normal` or `alternate`          | `0%` or `from`          |
    | `reverse` or `alternate-reverse` | `100%` or `to`          |

- `both`
  - : The animation will follow the rules for both forwards and backwards, thus extending the animation properties in both directions.

> [!NOTE]
> When you specify multiple comma-separated values on an `animation-*` property, they are applied to the animations in the order in which the [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)s appear. For situations where the number of animations and `animation-*` property values do not match, see [Setting multiple animation property values](Web-CSS-Guides-Animations-Using--529aa3a3f6.md).

> [!NOTE]
> `animation-fill-mode` has the same effect when creating [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) as it does for regular time-based animations.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode)

## Examples

### Setting fill mode

You can see the effect of `animation-fill-mode` in the following example. It demonstrates how you can make the animation remain in its final state rather than reverting to the original state (which is the default).

#### HTML

```html
<p>Move your mouse over the gray box!</p>
<div class="demo">
  <div class="grows-and-stays">This grows and stays big.</div>
  <div class="grows">This just grows.</div>
</div>
```

#### CSS

```css
.demo {
  border-top: 100px solid #cccccc;
  height: 300px;
}

@keyframes grow {
  0% {
    font-size: 0;
  }
  100% {
    font-size: 40px;
  }
}

.demo:hover .grows {
  animation-name: grow;
  animation-duration: 3s;
}

.demo:hover .grows-and-stays {
  animation-name: grow;
  animation-duration: 3s;
  animation-fill-mode: forwards;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode)

See [CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) for more examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-fill-mode)

## See also

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- JavaScript [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) API
- Other related animation properties: [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md), [animation-composition](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md), [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md), [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md), [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md), [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md), [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md), [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)
