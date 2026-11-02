---
title: MDN — `color-mix()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 545bd797f71cd299a93a49b9e3f530201f98d5eb164e6c34b2ce1c3daa1e7e39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1543
---

# MDN — `color-mix()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) · [Custom properties (--*): CSS variables](Web-CSS-Reference-Properties--bc5a3da729.md) · [`<color-interpolation-method>` CSS type](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) · [`<color>` CSS type](Web-CSS-Reference-Values-color_value--d48afe8bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/color-mix/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/color-mix/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.color.color-mix`

## Reference text

The **`color-mix()`** functional notation takes one or more [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values and returns the result of mixing them in a given colorspace by a given amount.

## Syntax

```css
/* Polar color space */
color-mix(in hsl, hsl(200 50 80), coral)
color-mix(in hsl, hsl(200 50 80) 20%, coral 80%)

/* Rectangular color space */
color-mix(in srgb, plum, #123456)
color-mix(in lab, plum 60%, #123456 50%)

/* With hue interpolation method */
color-mix(in lch increasing hue, hsl(200deg 50% 80%), coral)
color-mix(in lch longer hue, hsl(200deg 50% 80%) 44%, coral 16%)

/* With a color argument list */
color-mix(in oklab, teal)
color-mix(in oklab, teal 20%, olive 30%, blue 50%)
color-mix(in oklab, teal, olive, blue, purple)
```

### Parameters

The `color-mix( <color-interpolation-method>? , [ <color> && <percentage [0,100]>? ]#)` accepts the following parameters:

- [&lt;color-interpolation-method&gt;](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) *[optional]*
  - : Specifies what interpolation method should be used to mix the colors. It consists of the `in` keyword followed by a [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) (one of the color spaces listed in the [formal syntax](#formal_syntax), defaulting to `oklab`), and, optionally, a [&lt;hue-interpolation-method&gt;](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md), which defaults to `shorter hue`.

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : A color to mix; can be any valid `<color>` value.

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) *[optional]*
  - : A percentage value specifying the amount of the corresponding color to mix; can be any `<percentage>` value between `0%` and `100%`, inclusive.

### Return value

A `<color>`; the result of mixing the colors, in the given `<color-space>`, in the specified amounts and hue direction.

## Description

The `color-mix()` function enables mixing one or more [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values of any type, in a specific ratio, in a given colorspace, using either a shorter or longer hue interpolation method. Browsers support a plethora of color spaces; the `color-mix()` function enables a wide range of colors to be mixed, not limited to the sRGB color space.

[Interactive GitHub sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

This demo allows you to select two colors, `color-one` and `color-two`, and mix them, optionally setting each color's percentage, the color space in which the colors are mixed, and the interpolation method. The source colors are shown on the outside, and the mixed color is shown in the middle. You can change colors by clicking on them and choosing a new color using the resulting color picker. Change the percentage values of each color using the sliders. Change the color space via the drop-down menu.

### Choosing a color space

Choosing the correct color space is important for producing desired results. Given the same colors to mix, different color spaces may be more appropriate depending on the interpolation use case.

- If the result of physically mixing colored lights is desired, the CIE XYZ or srgb-linear color space is appropriate, because they are linear in light intensity.
- If colors need to be evenly spaced perceptually (such as in a gradient), the Oklab (and older Lab) color spaces are appropriate, because they are designed to be perceptually uniform.
- If avoiding graying out in color mixing is desired, i.e., maximizing chroma throughout the transition, the Oklch (and older LCH) color spaces work well.
- Only use sRGB if you need to match the behavior of a specific device or software that uses sRGB. The sRGB color space is neither linear-light nor perceptually uniform, and produces poorer results such as overly dark or grayish mixes.

### Color interpolation method

The [&lt;color-interpolation-method&gt;](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) specifies what interpolation method should be used to mix the colors. It consists of the `in` keyword and the color space the colors should be mixed in.
The color space must be one of the available color spaces listed in the [formal syntax](#formal_syntax). Depending on the color space used, you can optionally direct the hue to be mixed along a longer or shorter path.

The [`<rectangular-color-space>`](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) category includes [`srgb`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`srgb-linear`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`display-p3`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`a98-rgb`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`prophoto-rgb`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`rec2020`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`lab`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`oklab`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`xyz`](../glossary/Glossary-Color_space--ad2bcc55fd.md), [`xyz-d50`](../glossary/Glossary-Color_space--ad2bcc55fd.md), and [`xyz-d65`](../glossary/Glossary-Color_space--ad2bcc55fd.md).

The `<polar-color-space>` category includes [`hsl`](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md), [`hwb`](Web-CSS-Reference-Values-color_value-hwb--244577e662.md), [`lch`](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md), and [`oklch`](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md). With these you can optionally follow the color space name with a [&lt;hue-interpolation-method&gt;](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md). This value defaults to `shorter hue`, but can also be set to `longer hue`, `increasing hue`, or `decreasing hue`.

### Default color space and interpolation method

When mixing colors without specifying a color space, the `oklab` color space is used.

The following two declarations are equivalent:

```css
background-color: color-mix(red, blue);
background-color: color-mix(in oklab, red, blue);
```

When using a polar color space such as `oklch`, the hue interpolation method defaults to `shorter hue`. The following two declarations are equivalent:

```css
background-color: color-mix(in oklch, red, blue);
background-color: color-mix(in oklch shorter hue, red, blue);
```

### Color percentages

Each color can be declared with a `<percentage>` value between `0%` and `100%`, which specifies the amount of the corresponding color to mix. The percentages are normalized if the total value of the declared percentages does not equal `100%`.

When two colors are being mixed, the two color percentages (we'll refer to them as `p1` and `p2`) are normalized as follows:

- If both `p1` and `p2` are omitted, then `p1 = p2 = 50%`.
- If `p1` is omitted, then `p1 = 100% - p2`.
- If `p2` is omitted, then `p2 = 100% - p1`.
- If `p1 = p2 = 0%`, the function is invalid.
- If `p1 + p2 ≠ 100%`, then `p1' = p1 / (p1 + p2)` and `p2' = p2 / (p1 + p2)`, where `p1'` and `p2'` are the normalization results.
  - If `p1 + p2 < 100%`, then an alpha multiplier of `p1 + p2` is applied to the resulting color. This is similar to mixing in [`transparent`](Web-CSS-Reference-Values-named-color--b3c5a26326.md), with percentage `pt = 100% - p1 - p2`.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

## Examples

### Mixing two colors

This example demonstrates mixing two colors, red `#a71e14` at different percentages and white with no percentage given. The higher the percentage of `#a71e14` is mixed, the more red and less white the output color is.

#### HTML

```html
<ul>
  <li>0%</li>
  <li>25%</li>
  <li>50%</li>
  <li>75%</li>
  <li>100%</li>
  <li></li>
</ul>
```

#### CSS

The `color-mix()` function is used to add increasing percentages of red, up to 100%. The 6th [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) doesn't include a percentage for either color.

```css hidden
ul {
  display: flex;
  list-style-type: none;
  font-size: 150%;
  gap: 10px;
  border: 2px solid;
  padding: 10px;
}

li {
  padding: 10px;
  flex: 1;
  box-sizing: border-box;
  font-family: monospace;
  outline: 3px solid #a71e14;
  text-align: center;
}
```

```css
li:nth-child(1) {
  background-color: color-mix(in oklab, #a71e14 0%, white);
}

li:nth-child(2) {
  background-color: color-mix(in oklab, #a71e14 25%, white);
}

li:nth-child(3) {
  background-color: color-mix(in oklab, #a71e14 50%, white);
}

li:nth-child(4) {
  background-color: color-mix(in oklab, #a71e14 75%, white);
}

li:nth-child(5) {
  background-color: color-mix(in oklab, #a71e14 100%, white);
}

li:nth-child(6) {
  background-color: color-mix(in oklab, #a71e14, white);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

The total value of both colors in a `color-mix()` function is 100%, even if the values set by the developer don't total 100%. In this example, as only one color has a percentage assigned, the other color is implicitly given a percentage value so that the combined total equals 100%. In the last [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md), where neither color is assigned a percentage, both default to 50%.

### Mixing a list of colors

This example demonstrates passing a color argument list to `color-mix()`. The function accepts any number of colors, not just two, and each of them can optionally be given a percentage.

#### HTML

```html
<ul>
  <li>1 color</li>
  <li>3 colors, with percentages</li>
  <li>4 colors, no percentages</li>
</ul>
```

#### CSS

The first [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) mixes a single color, which resolves to that color. The second mixes three colors whose percentages total 100%. The third mixes four colors with no percentage, so each one gets an equal share.

```css hidden
ul {
  display: flex;
  list-style-type: none;
  font-size: 150%;
  gap: 10px;
  border: 2px solid;
  padding: 10px;
}

li {
  padding: 10px;
  flex: 1;
  box-sizing: border-box;
  font-family: monospace;
  text-align: center;
}
```

```css
li:nth-child(1) {
  background-color: color-mix(in oklab, teal);
}

li:nth-child(2) {
  background-color: color-mix(in oklab, teal 20%, olive 30%, blue 50%);
}

li:nth-child(3) {
  background-color: color-mix(in oklab, teal, olive, blue, purple);
}
```

```css hidden
@supports not (color: color-mix(in oklab, red, white, blue)) {
  body::before {
    content: "Your browser doesn't support color lists in the color-mix() function.";
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1rem 0;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

### Adding transparency

This example demonstrates using the `color-mix()` function to add transparency to a color by mixing any color with [`transparent`](Web-CSS-Reference-Values-named-color--b3c5a26326.md).

#### HTML

```html
<ul>
  <li>0%</li>
  <li>25%</li>
  <li>50%</li>
  <li>75%</li>
  <li>100%</li>
  <li></li>
</ul>
```

#### CSS

The `color-mix()` function is used to add increasing percentages of `red`, which is declared using a [custom property](Web-CSS-Reference-Properties--bc5a3da729.md) named `--base`, defined on the [:root](https://developer.mozilla.org/en-US/docs/Web/CSS/:root). The 6th [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) doesn't include a percentage, creating an output color that is half as opaque as the `--base` color. We include a striped background on the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) to make the transparency visible.

```css hidden
ul {
  display: flex;
  list-style-type: none;
  font-size: 150%;
  gap: 10px;
  border: 2px solid;
  padding: 10px;
}

li {
  padding: 10px;
  flex: 1;
  box-sizing: border-box;
  font-family: monospace;
  outline: 1px solid var(--base);
  text-align: center;
}
```

```css
:root {
  --base: red;
}

ul {
  background: repeating-linear-gradient(
    45deg,
    chocolate 0px 2px,
    white 2px 12px
  );
}

li:nth-child(1) {
  background-color: color-mix(in srgb, var(--base) 0%, transparent);
}

li:nth-child(2) {
  background-color: color-mix(in srgb, var(--base) 25%, transparent);
}

li:nth-child(3) {
  background-color: color-mix(in srgb, var(--base) 50%, transparent);
}

li:nth-child(4) {
  background-color: color-mix(in srgb, var(--base) 75%, transparent);
}

li:nth-child(5) {
  background-color: color-mix(in srgb, var(--base) 100%, transparent);
}

li:nth-child(6) {
  background-color: color-mix(in srgb, var(--base), transparent);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

In this way, the `color-mix()` function can be used to add transparency to any color, even if the color is already non-opaque (with an alpha channel value < 1). However, `color-mix()` can't be used to make a semi-transparent color fully opaque. For this, use a [relative color](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) with a CSS [color function](Web-CSS-Guides-Colors--d0bd84cf09.md). Relative colors can alter the value of any color channel, including increasing a color's alpha channel to render the color fully opaque.

### Using hue interpolation in color-mix()

This example demonstrates the hue interpolation methods available to the `color-mix()` function. When using hue [interpolation](Web-CSS-Reference-Values-color_value--d48afe8bad.md), the resulting hue is between the hue values of the colors being mixed. The value will be different based on which route is taken around the color wheel.

For more information, see [&lt;hue-interpolation-method&gt;](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md).

```html hidden
<p>longer</p>
<ul>
  <li>100%</li>
  <li>80%</li>
  <li>60%</li>
  <li>40%</li>
  <li>20%</li>
  <li>0%</li>
</ul>
<p>shorter</p>
<ul>
  <li>100%</li>
  <li>80%</li>
  <li>60%</li>
  <li>40%</li>
  <li>20%</li>
  <li>0%</li>
</ul>
<p>increasing</p>
<ul>
  <li>100%</li>
  <li>80%</li>
  <li>60%</li>
  <li>40%</li>
  <li>20%</li>
  <li>0%</li>
</ul>
<p>decreasing</p>
<ul>
  <li>100%</li>
  <li>80%</li>
  <li>60%</li>
  <li>40%</li>
  <li>20%</li>
  <li>0%</li>
</ul>
```

#### CSS

The `shorter hue` interpolation method takes the shorter route around the color wheel, whereas the `longer hue` interpolation method takes the longer route. With `increasing hue`, the route starts with increasing values. With `decreasing hue` the value decreases. We mix two [named-color](Web-CSS-Reference-Values-named-color--b3c5a26326.md) values to create a series of `lch()` intermediary colors that differ based on which route is taken around the color wheel. The mixed colors include `red`, `blue`, and `yellow` with LCH hue values of approximately 41deg, 301deg, and 100deg, respectively.

To reduce code redundancy, we used [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md) for both colors and for the interpolation method, setting different values on each [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md).

```css hidden
body {
  font-family: monospace;
}
ul {
  display: flex;
  list-style-type: none;
  font-size: 150%;
  gap: 10px;
  padding: 10px;
  margin: 0;
}

li {
  padding: 10px;
  flex: 1;
  outline: 1px solid var(--base);
  text-align: center;
}
```

```css
ul:nth-of-type(1) {
  --distance: longer; /* 52 degree hue increments */
  --base: red;
  --mixin: blue;
}
ul:nth-of-type(2) {
  /* 20 degree hue decrements */
  --distance: shorter;
  --base: red;
  --mixin: blue;
}
ul:nth-of-type(3) {
  /* 40 degree hue increments */
  --distance: increasing;
  --base: yellow;
  --mixin: blue;
}
ul:nth-of-type(4) {
  /* 32 degree hue decrements */
  --distance: decreasing;
  --base: yellow;
  --mixin: blue;
}

li:nth-child(1) {
  background-color: color-mix(
    in lch var(--distance) hue,
    var(--base) 100%,
    var(--mixin)
  );
}

li:nth-child(2) {
  background-color: color-mix(
    in lch var(--distance) hue,
    var(--base) 80%,
    var(--mixin)
  );
}

li:nth-child(3) {
  background-color: color-mix(
    in lch var(--distance) hue,
    var(--base) 60%,
    var(--mixin)
  );
}

li:nth-child(4) {
  background-color: color-mix(
    in lch var(--distance) hue,
    var(--base) 40%,
    var(--mixin)
  );
}

li:nth-child(5) {
  background-color: color-mix(
    in lch var(--distance) hue,
    var(--base) 20%,
    var(--mixin)
  );
}

li:nth-child(6) {
  background-color: color-mix(
    in lch var(--distance) hue,
    var(--base) 0%,
    var(--mixin)
  );
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

With `longer hue` the increments or decrements between colors will always be the same or larger than when using `shorter hue`. Use `increasing hue` or `decreasing hue` when the direction of the hue value change is more important than the length between values.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/color-mix)

## See also

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [&lt;color-interpolation-method&gt;](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)
- [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md)
- [CSS relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)
