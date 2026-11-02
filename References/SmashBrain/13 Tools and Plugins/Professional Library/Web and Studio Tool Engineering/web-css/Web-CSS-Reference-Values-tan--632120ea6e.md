---
title: MDN — `tan()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/tan
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8cfff539d2e6d522315413de860bc2c1a66661beb3c653329fc7519fbfe67c2f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — `tan()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<angle>` CSS type](Web-CSS-Reference-Values-angle--351b81e429.md) · [`atan()` CSS function](Web-CSS-Reference-Values-atan--319c60f122.md) · [`atan2()` CSS function](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/tan) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/tan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/tan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.tan`

## Reference text

The **`tan()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is a trigonometric function that returns the tangent of a number, which is a value between `−infinity` and `infinity`. The function contains a single calculation that must resolve to either a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or an [angle](Web-CSS-Reference-Values-angle--351b81e429.md) by interpreting the result of the argument as radians.

## Syntax

```css
/* Single <angle> values */
width: calc(100px * tan(45deg));
width: calc(100px * tan(0.125turn));
width: calc(100px * tan(0.785398163rad));

/* Single <number> values */
width: calc(100px * tan(0.5773502));
width: calc(100px * tan(1.732 - 1));

/* Other values */
width: calc(100px * tan(pi / 3));
width: calc(100px * tan(e));
```

### Parameters

The `tan(angle)` function accepts only one value as its parameter.

- `angle`
  - : A calculation which resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) or an [angle](Web-CSS-Reference-Values-angle--351b81e429.md). When specifying unitless numbers they are interpreted as a number of radians, representing an [angle](Web-CSS-Reference-Values-angle--351b81e429.md).

### Return value

The tangent of an `angle` will always return a number between `−∞` and `+∞`.

- If `angle` is `infinity`, `-infinity`, or `NaN`, the result is `NaN`.
- If `angle` is `0⁻`, the result is `0⁻`.
- If `angle` is one of the asymptote values (such as `90deg`, `270deg`, etc.), the result is _explicitly undefined_. Authors _must not_ rely on `tan()` returning any particular value for these inputs.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/tan)

## Examples

### Drawing parallelograms

The `tan()` function can be used to draw a parallelogram with a given bounding box.

#### HTML

```html
<div class="parallelogram"></div>
```

#### CSS

```css hidden
body {
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
}
```

```css
.parallelogram {
  --w: 400;
  --h: 200;
  --angle: 30deg;
  position: relative;
  width: calc(1px * var(--w));
  height: calc(1px * var(--h));
}
.parallelogram::before {
  content: "";
  position: absolute;
  width: calc(100% - 100% * var(--h) / var(--w) * tan(var(--angle)));
  height: 100%;
  transform-origin: 0 100%;
  transform: skewX(calc(0deg - var(--angle)));
  background-color: red;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/tan)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/tan)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/tan)

## See also

- [sin](Web-CSS-Reference-Values-sin--834b32da6a.md)
- [cos](Web-CSS-Reference-Values-cos--c81a2d6e82.md)
- [asin](https://developer.mozilla.org/en-US/docs/Web/CSS/asin)
- [acos](https://developer.mozilla.org/en-US/docs/Web/CSS/acos)
- [atan](Web-CSS-Reference-Values-atan--319c60f122.md)
- [atan2](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)
- [Using CSS typed arithmetic](Web-CSS-Guides-Values_and_units-Using_typed_arithmetic--d9d414adf6.md)
