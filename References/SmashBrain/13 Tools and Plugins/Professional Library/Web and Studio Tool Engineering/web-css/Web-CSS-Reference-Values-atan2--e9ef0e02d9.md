---
title: MDN — `atan2()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan2
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7121ee748c97ced2e1bbd4f9a1381a04dda0483e5a494064cfb76d23a50ef134
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — `atan2()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<angle>` CSS type](Web-CSS-Reference-Values-angle--351b81e429.md) · [`atan()` CSS function](Web-CSS-Reference-Values-atan--319c60f122.md) · [`cos()` CSS function](Web-CSS-Reference-Values-cos--c81a2d6e82.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan2) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/atan2/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/atan2/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.atan2`

## Reference text

The **`atan2()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is a trigonometric function that returns the inverse tangent of two values between `-infinity` and `infinity`. The function accepts two arguments and returns an [angle](Web-CSS-Reference-Values-angle--351b81e429.md) between `-180deg` and `180deg`, without implying any specific unit such as radians.

## Syntax

```css
/* Two <number> values */
transform: rotate(atan2(3, 2));

/* Two <dimension> values */
transform: rotate(atan2(1rem, -0.5rem));

/* Two <percentage> values */
transform: rotate(atan2(20%, -30%));

/* Other values */
transform: rotate(atan2(pi, 45));
transform: rotate(atan2(e, 30));
```

### Parameters

The `atan2(y, x)` function accepts two comma-separated values as its parameters. Each value can be a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), a [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md). Both values must be of the same type, although if they are [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension) they can be of different units (example: `atan2(100px, 5vw)` is valid).

- `y`
  - : The y-coordinate of the point. A calculation which resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), a [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md).
- `x`
  - : The x-coordinate of the point. A calculation which resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), a [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or a [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md).

### Return value

Given two values `x` and `y`, the function `atan2(y, x)` calculates and returns the [angle](Web-CSS-Reference-Values-angle--351b81e429.md) between the positive x-axis and the ray from the origin to the point `(x, y)`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan2)

## Examples

### Rotate elements

The `atan2()` function can be used to [rotate](Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md) elements as it returns an [angle](Web-CSS-Reference-Values-angle--351b81e429.md).

#### HTML

```html
<div class="box box-1"></div>
<div class="box box-2"></div>
<div class="box box-3"></div>
<div class="box box-4"></div>
<div class="box box-5"></div>
```

#### CSS

```css hidden
body {
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 50px;
}
```

```css
div.box {
  width: 100px;
  height: 100px;
  background: linear-gradient(orange, red);
}
div.box-1 {
  transform: rotate(atan2(3, 2));
}
div.box-2 {
  transform: rotate(atan2(3%, -2%));
}
div.box-3 {
  transform: rotate(atan2(-1, 0.5));
}
div.box-4 {
  transform: rotate(atan2(1, 0.5));
}
div.box-5 {
  transform: rotate(atan2(1rem, -0.5rem));
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan2)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan2)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan2)

## See also

- [sin](Web-CSS-Reference-Values-sin--834b32da6a.md)
- [cos](Web-CSS-Reference-Values-cos--c81a2d6e82.md)
- [tan](Web-CSS-Reference-Values-tan--632120ea6e.md)
- [asin](https://developer.mozilla.org/en-US/docs/Web/CSS/asin)
- [acos](https://developer.mozilla.org/en-US/docs/Web/CSS/acos)
- [atan](Web-CSS-Reference-Values-atan--319c60f122.md)
- [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md)
