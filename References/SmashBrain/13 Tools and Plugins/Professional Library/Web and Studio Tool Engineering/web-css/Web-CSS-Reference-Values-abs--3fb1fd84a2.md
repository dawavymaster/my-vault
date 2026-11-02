---
title: MDN — `abs()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/abs
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 110be2a37819553736b570000f7e569c8e04a30eb254e93d07e373d4a94862f0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 254
---

# MDN — `abs()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font-size` CSS property](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<calc-keyword>` CSS type](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md) · [`max()` CSS function](Web-CSS-Reference-Values-max--d4ae5c5429.md) · [`<number>` CSS type](Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/abs) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/abs/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/abs/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.abs`

## Reference text

The **`abs()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) returns the absolute value of the argument, as the same type as the input.

## Syntax

```css
/* abs( <calc-sum> ) */
abs(20% - 100px)
abs(var(--gradientAngle))
```

### Parameters

The `abs()` function accepts one parameter.

- `<calc-sum>`
  - : An expression or calculation that resolves to a [number](Web-CSS-Reference-Values-number--b3ba697ee0.md), a [dimension](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), a [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or a [calc-keyword](Web-CSS-Reference-Values-calc-keyword--f27026ea1f.md).

### Return value

The absolute value of `<calc-sum>`.

- If `<calc-sum>`'s numeric value is positive or `0⁺`, the function returns `<calc-sum>`.
- Otherwise, it returns `-1 * <calc-sum>`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/abs)

## Examples

### Positive variables

The `abs()` function can be used to ensure that a value is always positive. In the following example a CSS custom property `--font-size` is used as the value of [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md). Wrapping this custom property in `abs()` will convert a negative value to a positive one.

```css
h1 {
  font-size: abs(var(--font-size));
}
```

### Control gradient angle of direction

You can also control the gradient direction using `abs()` function. In the following example, with an angle of -45deg the gradient would start red and transition to blue. By using `abs()` to make the value positive, the gradient will start blue and transition to red.

```css
div {
  --deg: -45deg;
  background-image: linear-gradient(abs(var(--deg)), blue, red);
}
```

### Backwards compatible fallback

In browsers that lack support for CSS `abs()` function, you can use the CSS [max](Web-CSS-Reference-Values-max--d4ae5c5429.md) function to achieve the same result:

```css
p {
  line-height: max(var(--lh), -1 * var(--lh));
}
```

We use the [max](Web-CSS-Reference-Values-max--d4ae5c5429.md) function to return the largest (most positive) value from a list of two values: `var(--lh)` or `-1 * var(--lh)`. Irrespective of whether `--lh` is positive or negative, the calculated return value will always be positive, that is, an absolute number.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/abs)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/abs)

## See also

- [sign](Web-CSS-Reference-Values-sign--38521c2422.md)
