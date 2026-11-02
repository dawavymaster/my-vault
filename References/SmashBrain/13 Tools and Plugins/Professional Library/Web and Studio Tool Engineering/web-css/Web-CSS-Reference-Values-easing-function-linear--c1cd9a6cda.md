---
title: MDN — `linear()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 508ef145af8fadef0fed5ca352d3da670f98b0ddcde05465643e9d9de1ef972e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 609
---

# MDN — `linear()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<easing-function>` CSS type](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) · [`cubic-bezier()` CSS function](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/easing-function/linear/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/easing-function/linear/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.easing-function.linear-function`

## Reference text

The **`linear()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) creates a transition curve that progresses uniformly between points.
As an [easing-function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md), it creates transitions where the [interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) occurs at a constant rate from beginning to end.

## Syntax

```css
linear(0, 1)
linear(0, 0.25, 1)
linear(0, 0.25 75%, 1)
linear(0, 0.5 25% 75%, 1)
```

### Parameters

The function accepts two or more of the following values, which represent progress points in the animation timeline:

- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : Represents a point in time along the duration of the animation or transition.
    At least two values must be specified.
    The value `0` represents the start of the transition, and `1` represents the end.
    Values outside the `0` to `1` range are also allowed.

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) *[optional]*
  - : Indicates when the progress `<number>` is reached during the animation timeline.
    It can be specified after any `<number>` value except the first and last and can take up to two values.
    If two percentage values are specified, they define the length of the stop: the first percentage indicates the starting point and the second percentage indicates the ending point for that segment in the animation or transition. If no `<percentage>` value is specified, the progress values are distributed evenly along the timeline.

## Description

The `linear()` function allows the approximation of complex animations and transitions by interpolating linearly between the specified points.
A typical use of the `linear()` function is to provide many points to approximate any curve.

The `linear()` function creates transitions where progress occurs at a constant rate between specified points.
For example, `linear(0, 0.25, 1)` has linear stops of `0`, `0.25`, and `1`.
The animation starts at point `0`, moves linearly to `0.25`, and then continues linearly to point `1`.
Since no percentage is specified, the same duration (`50%`) is used for each segment, that is, from `0` to `0.25` and from `0.25` to `1`.

[Source image: Graphs of Input progress to Output progress, of which linear(0, 0.25, 1) shows a broken line connecting the origin, (0.5, 0.25), and (1, 1); and linear(0, 0.25 75%, 1) shows a broken line connecting the origin, (0.75, 0.25), and (1, 1).](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear/linear_function.svg)

By default, the stops are equidistant. For example, if there are five stops, they will occur at 0%, 25%, 50%, 75%, and 100% of the duration. You can use optional percentage values to provide finer control, defining when each progress value should occur and allowing for a more controlled progression of the transition.

Consider an animation with a duration time of 100 seconds and a change of 100 pixels. Let's look at a scenario where the easing of the animation is specified as `linear(0, 0.25 75%, 1)`. In this case, the animation progresses to 25 pixels (25% of its total change) in the first 75 seconds (75% of the duration). The last 75 pixels are applied in the remaining 25 seconds of the animation.

For the same animation, suppose the easing function is specified as `linear(0, 0.5 25% 75%, 1)`. Here, the animation reaches 50 pixels (50% of its total change) in 25 seconds (25% of the duration) and remains there for 50 seconds (75% - 25% of the duration). Then the last 50 pixels are applied in the remaining 25 seconds of the duration. Note that `linear(0, 0.5 25% 75%, 1)` is equivalent to `linear(0, 0.5 25%, 0.5 75%, 1)`.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear)

## Examples

### Using the linear() function

The following `linear()` functions are valid for use in CSS:

```css example-good
/* Three evenly distributed progress points */
linear(0, 0.25, 1)

/* Custom timing with percentage values */
linear(0, 0.5 25% 75%, 1)
```

The following `linear()` definitions are invalid:

```css example-bad
/* At least two parameters are required */
linear(0.5)

/* Percentages must be in ascending order */
linear(0, 0.25 80%, 0.5 60%, 1)

/* Values must be numbers */
linear(start, middle, end)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/easing-function/linear)

## See also

- Other easing functions: [cubic-bezier()](Web-CSS-Reference-Values-easing-function-cubic-bezier--51010b99ae.md) and [steps()](Web-CSS-Reference-Values-easing-function-steps--9f30dfb3d6.md)
- [CSS easing functions](Web-CSS-Guides-Easing_functions--18989f339d.md) module
- [`linear()` easing generator](https://linear-easing-generator.netlify.app/) by Jake Archibald
