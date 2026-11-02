---
title: MDN — `<color>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c429e0042fc4844e4cf1948898a281f70bf8c8551d138b90f90877602d453124
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 947
---

# MDN — `<color>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Interpolation](../glossary/Glossary-Interpolation--ea50b2bff0.md) · [Color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) · [Use of color](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Use_of_co--0047b271d9.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.color`

## Reference text

The **`<color>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents a color.
A `<color>` may also include an [alpha-channel](https://en.wikipedia.org/wiki/Alpha_compositing) _transparency value_, indicating how the color should [composite](https://drafts.csswg.org/compositing-1/#simplealphacompositing) with its background.

> [!NOTE]
> Although `<color>` values are precisely defined, their actual appearance may vary (sometimes significantly) from device to device. This is because most devices are not calibrated, and some browsers do not support output devices' [color profiles](https://en.wikipedia.org/wiki/ICC_profile).

## Syntax

```css
/* Named colors */
rebeccapurple
aliceblue

/* RGB Hexadecimal */
#f09
#ff0099

/* RGB (Red, Green, Blue) */
rgb(255 0 153)
rgb(255 0 153 / 80%)

/* HSL (Hue, Saturation, Lightness) */
hsl(150 30% 60%)
hsl(150 30% 60% / 80%)

/* HWB (Hue, Whiteness, Blackness) */
hwb(12 50% 0%)
hwb(194 0% 0% / 0.5)

/* Lab (Lightness, A-axis, B-axis) */
lab(50% 40 59.5)
lab(50% 40 59.5 / 0.5)

/* LCH (Lightness, Chroma, Hue) */
lch(52.2% 72.2 50)
lch(52.2% 72.2 50 / 0.5)

/* Oklab (Lightness, A-axis, B-axis) */
oklab(59% 0.1 0.1)
oklab(59% 0.1 0.1 / 0.5)

/* OkLCh (Lightness, Chroma, Hue) */
oklch(60% 0.15 50)
oklch(60% 0.15 50 / 0.5)

/* Relative CSS colors */
/* HSL hue change */
hsl(from red 240deg s l)
/* HWB alpha channel change */
hwb(from green h w b / 0.5)
/* LCH lightness change */
lch(from blue calc(l + 20) c h)

/* light-dark */
light-dark(white, black)
light-dark(rgb(255 255 255), rgb(0 0 0))
```

A `<color>` value can be specified using one of the methods listed below:

- By keywords: [named-color](Web-CSS-Reference-Values-named-color--b3c5a26326.md) (such as `blue` or `pink`), [&lt;system-color&gt;](Web-CSS-Reference-Values-system-color--bfd4e54605.md), and [`currentColor`](#currentcolor_keyword).
- By hexadecimal notations: [&lt;hex-color&gt;](Web-CSS-Reference-Values-hex-color--920ca3fa55.md) (such as `#ff0000`).
- By `<color-function>`, with parameters in a [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) using functional notations:
  - [sRGB](https://en.wikipedia.org/wiki/SRGB) color space: [hsl()](Web-CSS-Reference-Values-color_value-hsl--83fe495589.md), [hwb()](Web-CSS-Reference-Values-color_value-hwb--244577e662.md), and [rgb()](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md).
  - [CIELAB](https://en.wikipedia.org/wiki/CIELAB_color_space) color space: [lab()](Web-CSS-Reference-Values-color_value-lab--5306e7d65c.md) and [lch()](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md).
  - [Oklab](https://bottosson.github.io/posts/oklab/) color space: [oklab()](Web-CSS-Reference-Values-color_value-oklab--b89e3584e5.md) and [oklch()](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md).
  - Other color spaces: [color()](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md), [device-cmyk()](Web-CSS-Reference-Values-color_value-device-cmyk--b17d23adae.md).
- By using [relative color](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) syntax to output a new color based on an existing color. Any of the above color functions can take an **origin color** preceded by the `from` keyword and followed by definitions of the channel values for the new **output color**.
- By mixing two colors: [color-mix()](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md).
- By specifying a color that you want a contrasting color returned for: [contrast-color()](Web-CSS-Reference-Values-color_value-contrast-color--b32b6c6a07.md).
- By specifying two colors, using the first for light color-schemes and the second for dark color-schemes: [light-dark()](Web-CSS-Reference-Values-color_value-light-dark--51d5172439.md).

### `currentColor` keyword

The `currentColor` keyword represents the value of an element's [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property. This lets you use the `color` value on properties that do not receive it by default.

If `currentColor` is used as the value of the `color` property, it instead takes its value from the inherited value of the `color` property.

```html
<div class="container">
  The color of this text is blue.
  <div class="child"></div>
  This block is surrounded by a blue border.
</div>
```

```css
.container {
  color: blue;
  border: 1px dashed currentColor;
}
.child {
  background: currentColor;
  height: 9px;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

### Missing color components

Each component of any CSS color functions - except for those using the legacy comma-separated syntax - can be specified as the keyword `none` to be a missing component.

Explicitly specifying [missing components in color interpolation](#interpolation_with_missing_components) is useful for cases where you would like to [interpolate](../glossary/Glossary-Interpolation--ea50b2bff0.md) some color components but not others. For all other purposes, a missing component will effectively have a zero value in an appropriate unit: `0`, `0%`, or `0deg`. For example, the following colors are equivalent when used outside of interpolation:

```css
/* These are equivalent */
color: oklab(50% none -0.25);
color: oklab(50% 0 -0.25);

/* These are equivalent */
background-color: hsl(none 100% 50%);
background-color: hsl(0deg 100% 50%);
```

## Interpolation

Color interpolation happens with [gradients](Web-CSS-Reference-Values-gradient--e8134947df.md), [transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md), and [animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md).

When interpolating `<color>` values, they are first converted to a given color space, and then each component of the [computed values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) are interpolated linearly, with interpolation's speed being determined by the [easing function](Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) in transitions and animations. The interpolation color space defaults to Oklab, but can be overridden through [&lt;color-interpolation-method&gt;](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) in some color-related functional notations.

### Interpolation with missing components

#### Interpolating colors in the same space

When interpolating colors that are exactly in the interpolation color space, missing components from one color are replaced with existing values of the same components from the other color.
For example, the following two expressions are equivalent:

```css
color-mix(in oklch, oklch(none 0.2 10), oklch(60% none 30))
color-mix(in oklch, oklch(60% 0.2 10), oklch(60% 0.2 30))
```

> [!NOTE]
> If a component is missing from both colors, this component will be missing after the interpolation.

#### Interpolating colors from different spaces: analogous components

If any color to be interpolated is not in the interpolation color space, its missing components are transferred into the converted color based on **analogous components** of the same category as described in the following table:

| Category     | Analogous components |
| ------------ | -------------------- |
| Reds         | `R`, `X`             |
| Greens       | `G`, `Y`             |
| Blues        | `B`, `Z`             |
| Lightness    | `L`                  |
| Colorfulness | `C`, `S`             |
| Hue          | `H`                  |
| a            | `a`                  |
| b            | `b`                  |

For example:

- `X` (`0.2`) in `color(xyz 0.2 0.1 0.6)` is analogous to `R` (`50%`) in `rgb(50% 70% 30%)`.
- `H` (`0deg`) in `hsl(0deg 100% 80%)` is analogous to `H` (`140`) in `oklch(80% 0.1 140)`.

Using OkLCh as the interpolation color space and the two colors below as an example:

```css
lch(80% 30 none)
color(display-p3 0.7 0.5 none)
```

The preprocessing procedure is:

1. Replace the missing components in both colors with a zero value:

   ```css
   lch(80% 30 0)
   color(display-p3 0.7 0.5 0)
   ```

2. Convert both colors into the interpolation color space:

   ```css
   oklch(83.915% 0.0902 0.28)
   oklch(63.612% 0.1522 78.748)
   ```

3. If any component of the converted colors is analogous to a missing component in the corresponding original color, reset it as a missing component:

   ```css
   oklch(83.915% 0.0902 none)
   oklch(63.612% 0.1522 78.748)
   ```

4. Replace any missing component with the same component from the other converted color:

   ```css
   oklch(83.915% 0.0902 78.748)
   oklch(63.612% 0.1522 78.748)
   ```

## Accessibility

Some people have difficulty distinguishing colors. The [WCAG 2.2](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Use_of_co--0047b271d9.md) recommendation strongly advises against using color as the only means of conveying a specific message, action, or result. See [color and color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) for more information.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

## Examples

### Exploring color values

In this example, we provide a `<div>` and a text input. Entering a valid color into the input causes the `<div>` to adopt that color, allowing you to test our color values.

#### HTML

```html
<div></div>
<hr />
<label for="color">Enter a valid color value:</label>
<input type="text" id="color" />
```

```css hidden
div {
  height: 200px;
  width: 200px;
}
```

```js hidden
const inputElem = document.querySelector("input");
const divElem = document.querySelector("div");

function validTextColor(stringToTest) {
  if (stringToTest === "inherit" || stringToTest === "transparent") {
    return false;
  }

  const div = document.createElement("div");
  div.style.color = stringToTest;
  return !!div.style.color;
}

inputElem.addEventListener("input", () => {
  if (validTextColor(inputElem.value)) {
    divElem.style.backgroundColor = inputElem.value;
    divElem.textContent = "";
  } else {
    divElem.removeAttribute("style");
    divElem.textContent = "Invalid color value";
  }
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

### Generating fully saturated sRGB colors

This example shows fully saturated sRGB colors in the sRGB color space.

#### HTML

```html
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
```

#### CSS

```css hidden
body {
  display: flex;
  flex-wrap: wrap;
}
div {
  height: 80px;
  margin: 10px;
  width: 80px;
}
```

```css
div:nth-child(1) {
  background-color: hsl(0 100% 50%);
}
div:nth-child(2) {
  background-color: hsl(30 100% 50%);
}
div:nth-child(3) {
  background-color: hsl(60 100% 50%);
}
div:nth-child(4) {
  background-color: hsl(90 100% 50%);
}
div:nth-child(5) {
  background-color: hsl(120 100% 50%);
}
div:nth-child(6) {
  background-color: hsl(150 100% 50%);
}
div:nth-child(7) {
  background-color: hsl(180 100% 50%);
}
div:nth-child(8) {
  background-color: hsl(210 100% 50%);
}
div:nth-child(9) {
  background-color: hsl(240 100% 50%);
}
div:nth-child(10) {
  background-color: hsl(270 100% 50%);
}
div:nth-child(11) {
  background-color: hsl(300 100% 50%);
}
div:nth-child(12) {
  background-color: hsl(330 100% 50%);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

### Creating different shades of red

This example shows reds of different shades in the sRGB color space.

#### HTML

```html
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
```

#### CSS

```css hidden
body {
  display: flex;
  flex-wrap: wrap;
}
div {
  box-sizing: border-box;
  height: 80px;
  margin: 10px;
  width: 80px;
}
```

```css
div:nth-child(1) {
  background-color: hsl(0 100% 0%);
}
div:nth-child(2) {
  background-color: hsl(0 100% 20%);
}
div:nth-child(3) {
  background-color: hsl(0 100% 40%);
}
div:nth-child(4) {
  background-color: hsl(0 100% 60%);
}
div:nth-child(5) {
  background-color: hsl(0 100% 80%);
}
div:nth-child(6) {
  background-color: hsl(0 100% 100%);
  border: solid;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

### Creating reds of different saturation

This example shows reds of different saturations in the sRGB color space.

#### HTML

```html
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
<div></div>
```

#### CSS

```css hidden
body {
  display: flex;
  flex-wrap: wrap;
}
div {
  height: 80px;
  margin: 10px;
  width: 80px;
}
```

```css
div:nth-child(1) {
  background-color: hsl(0 0% 50%);
}
div:nth-child(2) {
  background-color: hsl(0 20% 50%);
}
div:nth-child(3) {
  background-color: hsl(0 40% 50%);
}
div:nth-child(4) {
  background-color: hsl(0 60% 50%);
}
div:nth-child(5) {
  background-color: hsl(0 80% 50%);
}
div:nth-child(6) {
  background-color: hsl(0 100% 50%);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value)

## See also

- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity): the property defining transparency at the element level
- [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md): the data type representing the hue angle of a color
- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [border-color](Web-CSS-Reference-Properties-border-color--f1fc4640ec.md), [box-shadow](Web-CSS-Reference-Properties-box-shadow--3671c335c8.md), [outline-color](Web-CSS-Reference-Properties-outline-color--133091f0ae.md), [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md): common properties that use `<color>`
- [color_value/color](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md) function
- [Applying color to HTML elements using CSS](Web-CSS-Guides-Colors-Applying_color--16154875a8.md)
- [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)
- [New functions, gradients, and hues in CSS colors (Level 4)](https://developer.mozilla.org/en-US/blog/css-color-module-level-4/) on MDN blog (2023)
