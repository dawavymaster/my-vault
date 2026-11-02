---
title: MDN — `<easing-function>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3c81c3b8f898e5170c1d01cd5b5bcf6f19d09549393db7bfa3d7ee95b9aa5a4b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 828
---

# MDN — `<easing-function>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [`animation-timing-function` CSS property](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md) · [`transition-timing-function` CSS property](Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/easing-function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/easing-function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.easing-function`

## Reference text

The **`<easing-function>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a mathematical function that describes the rate at which a value changes.

This transition between two values may be applied in different situations. It may be used to describe how fast values change during animations. This lets you vary the animation's speed over the course of its duration. You can specify an easing function for CSS [transition](Web-CSS-Reference-Properties-transition-timing-function--6440f927ab.md) and [animation](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md) properties.

## Syntax

```css
/* Keyword linear easing function */
linear                /* linear(0, 1) */

/* Custom linear easing functions */
linear(0, 0.25, 1)
linear(0, 0.25 75%, 1)

/* Keyword cubic Bézier easing functions */
ease                  /* cubic-bezier(0.25, 0.1, 0.25, 1) */
ease-in               /* cubic-bezier(0.42, 0, 1, 1) */
ease-out              /* cubic-bezier(0, 0, 0.58, 1) */
ease-in-out           /* cubic-bezier(0.42, 0, 0.58, 1) */

/* Custom cubic Bézier easing function */
cubic-bezier(0.25, 0.1, 0.25, 1)

/* Keyword step easing functions */
step-start            /* steps(1, jump-start) */
step-end              /* steps(1, jump-end) */

/* Custom step easing functions */
steps(4, end)
steps(10, jump-both)
```

### Values

An `<easing-function>` can be one of the following types:

- `<linear-easing-function>`
  - : Creates transitions that progress at a constant rate. This function can be specified using one of the following:
    - `linear`
      - : Specifies a constant rate of interpolation, with no change in the rate of progress throughout the duration (that is, no acceleration or deceleration).
        This keyword value is equivalent to `linear(0, 1)`.
        It can also be represented as `cubic-bezier(0, 0, 1, 1)`.

        [Source image: Graph of Input progress to Output progress showing a line extending from the origin to (1, 1).](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear.svg)

        > [!NOTE]
        > The `linear` keyword is always interpreted as `linear(0, 1)`, whereas the function `linear(0, 1)` is interpreted as `linear(0 0%, 1 100%)`.

    - [linear()](Web-CSS-Reference-Values-easing-function-linear--c1cd9a6cda.md)
      - : Defines multiple points of progress using [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) values, with optional [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values to control their timing.

- `<cubic-bezier-easing-function>`
  - : Creates smooth transitions with variable rates of change. This function can be specified using one of the following:
    - `ease`
      - : Represents the easing function `cubic-bezier(0.25, 0.1, 0.25, 1)`.
        It indicates that the interpolation starts slowly, accelerates sharply, and then slows gradually towards the end.
        It is similar to the `ease-in-out` keyword, though it accelerates more sharply at the beginning.

    - `ease-in`
      - : Represents the easing function `cubic-bezier(0.42, 0, 1, 1)`.
        It indicates that the interpolation starts slowly, then progressively speeds up until the end, at which point it stops abruptly.

    - `ease-out`
      - : Represents the easing function `cubic-bezier(0, 0, 0.58, 1)`.
        It indicates that the interpolation starts abruptly and then progressively slows down towards the end.

    - `ease-in-out`
      - : Represents the easing function `cubic-bezier(0.42, 0, 0.58, 1)`.
        It indicates that the interpolation starts slowly, speeds up, and then slows down towards the end.
        At the beginning, it behaves like the `ease-in` keyword; at the end, it is like the `ease-out` keyword.

        [Source image: Graphs of Input progress to Output progress, of which ease shows a curved line quickly rising from the origin to (1, 1); ease-in shows a shallow curved line from the origin that straightens out as it approaches (1, 1); ease-out shows a straight diagonal line that slightly curves as it gets close to (1, 1); and ease-in-out shows a symmetrical, S-shaped line curving from the origin to (1, 1).](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/ease.svg)

    - [cubic-bezier()](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md)
      - : Defines a custom curve using four [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) values that specify the coordinates of two control points.
        The x-coordinates must be in the range `[0, 1]`.

- `<step-easing-function>`
  - : Creates stepped transitions that divides the animation into a set number of equal-length intervals, causing the animation to jump from one step to the next rather than transitioning smoothly.
    This function can be specified using one of the following:
    - `step-start`
      - : Represents the easing function `steps(1, jump-start)` or `steps(1, start)`.
        It indicates that the interpolation jumps immediately to its final state, where it stays until the end.

    - `step-end`
      - : Represents the easing function `steps(1, jump-end)` or `steps(1, end)`.
        It indicates that the interpolation stays in its initial state until the end, at which point it jumps directly to its final state.

        [Source image: Two graphs of Input progress to Output progress. In the step-start graph, an unfilled circle represents the origin point (0, 0), with a horizontal line extending from (0, 1) to (1, 1). In the step-end graph, a horizontal line extends from the origin to (1, 0), with an unfilled circle at (1,0) and a solid circle at (1, 1).](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/step.svg)

    - [steps()](Web-CSS-Reference-Values-easing-function-steps--9f30dfb3d6.md)
      - : Creates a stair-shaped curve using an [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md) to specify the number of intervals and an optional keyword to control the timing of jumps.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function)

## Examples

### Comparing the easing functions

This example provides a comparison between the different easing functions using an animation. From the drop-down menu, you can select an easing function – there are a couple of keywords and some `cubic-bezier()` and `steps()` options. After selecting an option, you can start and stop the animation using the provided button.

#### HTML

```html
<div>
  <div></div>
</div>
<ul>
  <li>
    <button class="animation-button">Start animation</button>
  </li>
  <li>
    <label for="easing-select">Choose an easing function:</label>
    <select id="easing-select">
      <option selected>linear</option>
      <option>linear(0, 0.5 50%, 1)</option>
      <option>ease</option>
      <option>ease-in</option>
      <option>ease-in-out</option>
      <option>ease-out</option>
      <option>cubic-bezier(0.1, -0.6, 0.2, 0)</option>
      <option>cubic-bezier(0, 1.1, 0.8, 4)</option>
      <option>steps(5, end)</option>
      <option>steps(3, start)</option>
      <option>steps(4)</option>
    </select>
  </li>
</ul>
```

#### CSS

```css
body > div {
  position: relative;
  height: 100px;
}

div > div {
  position: absolute;
  width: 50px;
  height: 50px;
  background-color: blue;
  background-image: radial-gradient(
    circle at 10px 10px,
    rgb(25 255 255 / 80%),
    rgb(25 255 255 / 40%)
  );
  border-radius: 50%;
  top: 25px;
  animation: 1.5s infinite alternate;
}

@keyframes move-right {
  from {
    left: 10%;
  }

  to {
    left: 90%;
  }
}

li {
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 20px;
}
```

#### JavaScript

```js
const selectElem = document.querySelector("select");
const startBtn = document.querySelector("button");
const divElem = document.querySelector("div > div");

startBtn.addEventListener("click", () => {
  if (startBtn.textContent === "Start animation") {
    divElem.style.animationName = "move-right";
    startBtn.textContent = "Stop animation";
    divElem.style.animationTimingFunction = selectElem.value;
  } else {
    divElem.style.animationName = "unset";
    startBtn.textContent = "Start animation";
  }
});

selectElem.addEventListener("change", () => {
  divElem.style.animationTimingFunction = selectElem.value;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function)

## See also

- [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) module
- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) module
- [`linear()` easing generator](https://linear-easing-generator.netlify.app/) by Jake Archibald
- [cubic-bezier.com](https://cubic-bezier.com/) by Lea Verou
