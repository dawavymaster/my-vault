---
title: MDN — `hypot()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hypot
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1f6f562c68ee68e8621297d5b2312cdeefd1ae08766421b302f3b9485ac9dab
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 384
---

# MDN — `hypot()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`exp()` CSS function](Web-CSS-Reference-Values-exp--8d9ba07c95.md) · [`log()` CSS function](Web-CSS-Reference-Values-log--cc677d6942.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hypot) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/hypot/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/hypot/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.hypot`

## Reference text

The **`hypot()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) is an exponential function that returns the [square root](https://en.wikipedia.org/wiki/Square_root) of the sum of squares of its parameters.

While [pow](Web-CSS-Reference-Values-pow--440101e5d8.md) and [sqrt](Web-CSS-Reference-Values-sqrt--3c45dac766.md) only work on unitless numbers, `hypot()` accepts values with units, but they all must have the same [type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md).

## Syntax

```css
/* A <number> value */
width: hypot(2em); /* 2em */
width: hypot(3em, 4em); /* 5em */
width: hypot(30px, 40px); /* 50px */
width: hypot(48px, 64px); /* 80px */
width: hypot(3px, 4px, 5px); /* 7.0710678118654755px */
```

### Parameters

The `hypot(x [, ...]#)` function accepts one or more comma-separated calculations as its parameters.

- `x`, `x2`, ..., `xN`
  - : A calculation that resolves to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md).

### Return value

Returns a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), [&lt;dimension&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/dimension), or [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) (based on the inputs), which is the square root of the sum of squares of its parameters.

- If any of the inputs is `infinite`, the result is `+∞`.
- If a single parameter is provided, the result is the absolute value of its input. `hypot(2em)` and `hypot(-2em)` both resolve to `2em`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hypot)

## Examples

### Sizes based on hypot function

This example shows how you can use the `hypot()` function to calculate sizes.

#### HTML

```html
<div class="boxes">
  <div class="box">100px</div>
  <div class="box one">100px</div>
  <div class="box two">141.42px</div>
  <div class="box three">250px</div>
</div>
```

#### CSS

Here we are using [CSS custom properties](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) to define the sizes to be used. First we declare the first size (`--size-0`) which is then used to calculate the other sizes.

- `--size-1` is calculated with the hypotenuse of `--size-0` (100px). This takes the square value and, as there is no other value, returns the square root of the value, which results in 100px.
- `--size-2` is calculated with the hypotenuse of `--size-0` (100px), twice. This takes the square of the value (100px \* 100px = 10000px<sup>2</sup>) and adds it to the square of `--size-0` again (10000px<sup>2</sup> + 10000px<sup>2</sup> = 20000px<sup>2</sup>) and returns the square root of the sum (√(20000px<sup>2</sup>)), which results in 141.42px.
- `--size-3` is calculated with the hypotenuse `--size-0` \* 1.5 (150px) and `--size-0` \* 2 (200px). The result is the square root of the sum of their squares: The values are squared (22500px<sup>2</sup> and 40000px<sup>2</sup>) and added together (62500px<sup>2</sup>), with the sum square-rooted (√(62500px<sup>2</sup>)) being 250px.

```css
:root {
  --size-0: 100px;
  --size-1: hypot(var(--size-0)); /*  100px */
  --size-2: hypot(var(--size-0), var(--size-0)); /*  141.42px */
  --size-3: hypot(
    calc(var(--size-0) * 1.5),
    calc(var(--size-0) * 2)
  ); /*  250px */
}
```

```css hidden
.boxes {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-around;
}

.box {
  width: var(--size-0);
  height: var(--size-0);
  background-color: tomato;
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
}
```

The sizes are then applied as the `width` and `height` values of the selectors.

```css
.one {
  width: var(--size-1);
  height: var(--size-1);
}
.two {
  width: var(--size-2);
  height: var(--size-2);
}
.three {
  width: var(--size-3);
  height: var(--size-3);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hypot)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hypot)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hypot)

## See also

- [pow](Web-CSS-Reference-Values-pow--440101e5d8.md)
- [sqrt](Web-CSS-Reference-Values-sqrt--3c45dac766.md)
- [log](Web-CSS-Reference-Values-log--cc677d6942.md)
- [exp](Web-CSS-Reference-Values-exp--8d9ba07c95.md)
