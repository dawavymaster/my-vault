---
title: MDN — `steps()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5dc9d13a37015d0f84e04c9e9197fe65f1c6f3785ae3a26d01e7f32551acfbe6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 492
---

# MDN — `steps()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`cubic-bezier()` CSS function](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md) · [`linear()` CSS function](Web-CSS-Reference-Values-easing-function-linear--c1cd9a6cda.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/easing-function/steps/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/easing-function/steps/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.easing-function.steps`

## Reference text

The **`steps()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) defines a transition that divides the input time into a specified number of intervals that are equal in length. This subclass of step functions are sometimes also called _staircase functions_.

## Syntax

```css
/* Different intervals */
steps(2, end)
steps(4, jump-end)
steps(12, end)

/* Different jump positions */
steps(3, jump-start)
steps(3, jump-end)
steps(3, jump-none)
steps(3, jump-both)
```

### Parameters

The function accepts the following parameters:

- `<integer>`
  - : Represents the number of equidistant intervals or 'steps'.
    It must be a positive integer greater than `0` unless the second parameter is `jump-none`, in which case, it must be a positive integer greater than `1`.

- `<step-position>`
  - : Specifies when the jump between values occurs.
    If omitted, it defaults to `end`.
    The possible keyword values include:
    - `jump-start` or `start`
      - : Indicates that the first step happens when the animation begins.
    - `jump-end` or `end`
      - : Indicates that the last step happens when the animation ends.
    - `jump-none`
      - : Indicates neither early nor late jumps happen.
    - `jump-both`
      - : Indicates both early and late jumps happen.

## Description

The `steps()` function divides the animation duration into equal intervals.
For example, `steps(4, end)` divides the animation into four equal intervals, with values changing at the end of each interval except the last change which occurs at the animation's end.

If an animation contains multiple segments, the specified number of steps applies to each segment. For example, if an animation has three segments and uses `steps(2)`, there will be six steps in total, with two steps per segment.

The following image shows the effect of different `<step-position>` values when the jumps occur:

```css
steps(2, jump-start)  /* Or steps(2, start) */
steps(4, jump-end)    /* Or steps(4, end) */
steps(5, jump-none)
steps(3, jump-both)
```

[Source image: Graphs of Input progress to Output progress, of which steps(2, jump-start) shows horizontal lines extending 0.5 unit from (0, 0.5) and (0.5, 1), respectively, with empty circles at the origin and (0.5, 0.5); steps(4, jump-end) shows horizontal lines extending 0.25 unit from (0, 0), (0.25, 0.25), (0.5, 0.5), and (0.75, 0.75), respectively, with unfilled circles at (0.25, 0), (0.5, 0.25), and (0.75, 0.5), and a solid circle at (1, 1); steps(5, jump-none) shows horizontal lines extending 0.2 unit from (0, 0), (0.2, 0.25), (0.4, 0.5), (0.6, 0.75), and (0.8, 1), respectively, with unfilled circles at (0.2, 0), (0.4, 0.25), (0.6, 0.5), and (0.8, 0.75); steps(3, jump-both) shows horizontal lines extending 1/3 unit from (0, 0.25), (1/3, 0.5), and (2/3, 0.75), respectively, with a solid circle at (1, 1) and unfilled circles at the origin, (1/3, 0.25), (2/3, 0.5), and (1, 0.75).](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps/jump.svg)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps)

## Examples

### Using the steps() function

The following `steps()` functions are valid:

```css example-good
/* Five steps with jump at the end */
steps(5, end)

/* Two steps with jump at the start */
steps(2, start)

/* Using default second parameter */
steps(2)
```

The following `steps()` functions are invalid:

```css example-bad
/* First parameter must be an <integer>, not a real value */
steps(2.0, jump-end)

/* Number of steps must be positive */
steps(-3, start)

/* Number of steps must be at least 1 */
steps(0, jump-none)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/steps)

## See also

- Other easing functions: [cubic-bezier()](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md) and [linear()](Web-CSS-Reference-Values-easing-function-linear--c1cd9a6cda.md)
- [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) module
- [Step function](https://en.wikipedia.org/wiki/Step_function) on Wikipedia
