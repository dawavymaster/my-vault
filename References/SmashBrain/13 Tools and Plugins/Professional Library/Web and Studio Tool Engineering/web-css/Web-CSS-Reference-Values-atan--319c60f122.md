---
title: MDN — `atan()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a3d4f6fad05fc805e38770e48505bbdc70ae9eb970b69553e3eb7e6fd26b657
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — `atan()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<angle>` CSS type](Web-CSS-Reference-Values-angle--351b81e429.md) · [`atan2()` CSS function](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md) · [`cos()` CSS function](Web-CSS-Reference-Values-cos--c81a2d6e82.md) · [`<number>` CSS type](Web-CSS-Reference-Values-number--b3ba697ee0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/atan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/atan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.atan`

## Reference text

The **`atan()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is a trigonometric function that returns the inverse tangent of a number between `-∞` and `+∞`. The function contains a single calculation that returns an [angle](Web-CSS-Reference-Values-angle--351b81e429.md) between `-90deg` and `90deg`.

## Syntax

```css
/* Single <number> values */
transform: rotate(atan(1));
transform: rotate(atan(4 * 50));

/* Other values */
transform: rotate(atan(pi / 2));
transform: rotate(atan(e * 3));
```

### Parameters

The `atan(number)` function accepts only one value as its parameter.

- `number`
  - : A calculation which resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) between `-∞` and `+∞`.

### Return value

The inverse tangent of a `number` will always return an [angle](Web-CSS-Reference-Values-angle--351b81e429.md) between `-90deg` and `90deg`.

- If `number` is `0⁻`, the result is `0⁻`.
- If `number` is `+∞` the result is `90deg`.
- If `number` is `-∞` the result is `-90deg`.

That is:

- `atan(-infinity)` representing `-90deg`.
- `atan(-1)` representing `-45deg`
- `atan(0)` representing `0deg`
- `atan(1)` representing `45deg`
- `atan(infinity)` representing `90deg`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan)

## Examples

### Rotate elements

The `atan()` function can be used to [rotate](Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md) elements as it returns an [angle](Web-CSS-Reference-Values-angle--351b81e429.md).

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
  transform: rotate(atan(-99999));
}
div.box-2 {
  transform: rotate(atan(-1));
}
div.box-3 {
  transform: rotate(atan(0));
}
div.box-4 {
  transform: rotate(atan(1));
}
div.box-5 {
  transform: rotate(atan(99999));
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/atan)

## See also

- [sin](Web-CSS-Reference-Values-sin--834b32da6a.md)
- [cos](Web-CSS-Reference-Values-cos--c81a2d6e82.md)
- [tan](Web-CSS-Reference-Values-tan--632120ea6e.md)
- [asin](https://developer.mozilla.org/en-US/docs/Web/CSS/asin)
- [acos](https://developer.mozilla.org/en-US/docs/Web/CSS/acos)
- [atan2](Web-CSS-Reference-Values-atan2--e9ef0e02d9.md)
