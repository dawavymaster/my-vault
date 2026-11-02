---
title: MDN — `hsl()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5fc4e267a3cb17c7eb373418ca0fe3e49af077ffb365c79baa0dfc354f6c4235
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1722
---

# MDN — `hsl()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [CSSStyleDeclaration: getPropertyValue() method](../web-api/Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) · [HTMLElement: style property](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [Color format converter](Web-CSS-Guides-Colors-Color_format_converter--3ffd9b5e2f.md) · [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/hsl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/hsl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.color.hsl`
- spec-urls: `['https://drafts.csswg.org/css-color-5/#relative-HSL', 'https://drafts.csswg.org/css-color/#the-hsl-notation']`

## Reference text

> [!NOTE]
> The `hsla()` functional notation is an alias for `hsl()`. They are exactly equivalent. It is recommended to use `hsl()`.

The **`hsl()`** functional notation expresses a color in the [sRGB](../glossary/Glossary-RGB--2c5cf715e5.md) [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) according to its _hue_, _saturation_, and _lightness_ components. An optional _alpha_ component represents the color's transparency.

Defining _complementary colors_ with `hsl()` can be done by adding or subtracting 180 degrees from the hue value, as they are positioned on the same diameter of the [color wheel](https://developer.mozilla.org/en-US/docs/Glossary/color%20wheel). For example, if the hue angle of a color is `10deg`, its complementary has `190deg` as its hue angle.

[MDN InteractiveExample — CSS Demo: hsl()](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

```css interactive-example-choice
background: hsl(50 80% 40%);
```

```css interactive-example-choice
background: hsl(150deg 30% 60%);
```

```css interactive-example-choice
background: hsl(0.3turn 60% 45% / 0.7);
```

```css interactive-example-choice
background: hsl(0 80% 50% / 25%);
```

```html interactive-example
<section id="default-example">
  <div class="transition-all" id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  min-width: 100%;
  min-height: 100%;
  padding: 10%;
}
```

## Syntax

```css
/* Absolute values */
hsl(120deg 75% 25%)
hsl(120 75 25) /* deg and % units are optional */
hsl(120deg 75% 25% / 60%)
hsl(none 75% 25%)

/* Relative values */
hsl(from green h s l / 0.5)
hsl(from #123456 h s calc(l + 20))
hsl(from rgb(200 0 0) calc(h + 30) s calc(l + 30))

/* Legacy 'hsla()' alias */
hsla(120deg 75% 25% / 60%)

/* Legacy format */
hsl(120, 75%, 25%)
hsl(120deg, 75%, 25%, 0.8)
```

> [!NOTE]
> `hsl()`/`hsla()` can also be written in a legacy form in which all values are separated with commas, for example `hsl(120, 75%, 25%)` or `hsla(120deg, 75%, 25%, 0.8)`. The `none` value is not permitted in the comma-separated legacy syntax, the `deg` on the hue value is optional, and the `%` units are required for the saturation and lightness values.

### Values

Below are descriptions of the allowed values for both absolute and [relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md).

#### Absolute value syntax

```plain
hsl(H S L[ / A])
```

The parameters are as follows:

- `H`
  - : A [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), an [angle](Web-CSS-Reference-Values-angle--351b81e429.md), or the keyword `none` (equivalent to `0deg` in this case) representing the color's [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) angle.

    > [!NOTE]
    > The angles corresponding to particular hues differ across the sRGB (used by `hsl()` and [hwb()](Web-CSS-Reference-Values-color_value-hwb--244577e662.md)), CIELAB (used by [lch()](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md)), and Oklab (used by [oklch()](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md)) color spaces. See the [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) reference page for more detail and examples.

- `S`
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or the keyword `none` (equivalent to `0%` in this case). This value represents the color's saturation. Here `100%` is completely saturated, while `0%` is completely unsaturated (gray).
- `L`
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or the keyword `none` (equivalent to `0%` in this case). This value represents the color's lightness. Here `100%` is white, `0%` is black, and `50%` is "normal".
- `A` *[optional]*
  - : An [&lt;alpha-value&gt;](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md) representing the alpha channel value of the color, where the number `0` corresponds to `0%` (fully transparent) and `1` corresponds to `100%` (fully opaque). Additionally, the keyword `none` can be used to explicitly specify no alpha channel. If the `A` channel value is not explicitly specified, it defaults to 100%. If included, the value is preceded by a slash (`/`).

> [!NOTE]
> See [Missing color components](Web-CSS-Reference-Values-color_value--d48afe8bad.md) for more information on the effect of `none`.

> [!NOTE]
> Absolute `hsl()` colors are serialized to [rgb()](Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md) values. The values of the red, green, and blue components may be rounded in serialization.

#### Relative value syntax

```plain
hsl(from <color> H S L[ / A])
```

The parameters are as follows:

- `from <color>`
  - : The keyword `from` is always included when defining a relative color, followed by a [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value representing the **origin color**. This is the original color that the relative color is based on. The origin color can be _any_ valid [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) syntax, including another relative color.
- `H`
  - : A [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md), an [angle](Web-CSS-Reference-Values-angle--351b81e429.md), or the keyword `none` (equivalent to `0deg` in this case) representing the output color's [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) angle.
- `S`
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or the keyword `none` (equivalent to `0%` in this case). This represents the saturation of the output color. Here `100%` is completely saturated, while `0%` is completely unsaturated (gray).
- `L`
  - : A [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) or the keyword `none` (equivalent to `0%` in this case). This represents the lightness of the output color. Here `100%` is white, `0%` is black, and `50%` is "normal".
- `A` *[optional]*
  - : An [&lt;alpha-value&gt;](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md) representing the alpha channel value of the output color, where the number `0` corresponds to `0%` (fully transparent) and `1` corresponds to `100%` (fully opaque). Additionally, the keyword `none` can be used to explicitly specify no alpha channel. If the `A` channel value is not explicitly specified, it defaults to the alpha channel value of the origin color. If included, the value is preceded by a slash (`/`).

> [!NOTE]
> To fully enable the representation of the full spectrum of visible colors, the output of relative `hsl()` color functions is serialized to `color(srgb)`. That means that querying the output color value via the [HTMLElement.style](../web-api/Web-API-HTMLElement-style--e3fa4f3b49.md) property or the [CSSStyleDeclaration.getPropertyValue()](../web-api/Web-API-CSSStyleDeclaration-getPropertyValue--32d30748a0.md) method returns the output color as a [`color(srgb ...)`](Web-CSS-Reference-Values-color_value-color--0937e8fd34.md) value.

#### Defining relative color output channel components

When using relative color syntax inside an `hsl()` function, the browser converts the origin color into an equivalent HSL color (if it is not already specified as such). The color is defined as three distinct color channel values — `h` (hue), `s` (saturation), and `l` (lightness) — plus an alpha channel value (`alpha`). These channel values are made available inside the function to be used when defining the output color channel values:

- The `h` value is resolved to a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) between `0` and `360`, inclusive, that represents the origin color's [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) degree value.
- The `s` and `l` values are each resolved to a `<number>` between `0` and `100`, inclusive, where `100` is equivalent to `100%`.
- The `alpha` value is resolved to a `<number>` between `0` and `1`, inclusive.

When defining a relative color, the different channels of the output color can be expressed in several different ways. Below, we'll study some examples to illustrate these.

In the first two examples below, we are using relative color syntax. However, the first one outputs the same color as the origin color and the second one outputs a color not based on the origin color at all. They don't really create relative colors! You'd be unlikely to ever use these in a real codebase, and would probably just use an absolute color value instead. We included these examples as a starting point for learning about relative `hsl()` syntax.

Let's start with an origin color of `rgb(255 0 0)` (equivalent to `hsl(0 100% 50%)`). The following function outputs the same color as the origin color — it uses the origin color's `h`, `s`, and `l` channel values (`0`, `100%`, and `50%`) as the output channel values:

```css
hsl(from rgb(255 0 0) h s l)
```

This function's output color is the sRGB `color()` equivalent of `hsl(0 100% 50%)`: `color(srgb 1 0 0)`.

The next function uses absolute values for the output color's channel values, outputting a completely different color not based on the origin color:

```css
hsl(from rgb(255 0 0) 240 60% 70%)
```

In the above case, the output color is the sRGB `color()` equivalent of `hsl(240 60% 70%)`: `color(srgb 0.52 0.52 0.88)`.

The following function creates a relative color based on the origin color:

```css
hsl(from rgb(255 0 0) h 30% 60%)
```

This example:

- Converts the origin color (`rgb(255 0 0)`) into an `hsl()` equivalent (`hsl(0 100% 50%)`).
- Sets the `H` channel value for the output color to those of the origin color `hsl()` equivalent's `H` channel value — `0`.
- Sets the output color's `S` and `L` channel values to new values not based on the origin color: `30%` and `60%`, respectively.

The final output color is the equivalent of `hsl(0 30% 60%)` in the sRGB color space — `color(srgb 0.72 0.48 0.48)`.

> [!NOTE]
> As mentioned above, if the output color is using a different color model to the origin color, the origin color is converted to the same model as the output color in the background so that it can be represented in a way that is compatible (i.e., using the same channels).

In the examples we've seen so far in this section, the alpha channels have not been explicitly specified for either the origin or output colors. When the output color alpha channel is not specified, it defaults to the same value as the origin color alpha channel. When the origin color alpha channel is not specified (and it is not a relative color), it defaults to `1`. Therefore, the origin and output alpha channel values are `1` for the above examples.

Let's look at some examples that specify origin and output alpha channel values. The first one specifies the output alpha channel value as being the same as the origin alpha channel value, whereas the second one specifies a different output alpha channel value, unrelated to the origin alpha channel value.

```css
hsl(from rgb(255 0 0 / 0.8) h s l / alpha)
/* Computed output color: color(srgb 1 0 0 / 0.8) */

hsl(from rgb(255 0 0 / 0.8) h s l / 0.5)
/* Computed output color: color(srgb 1 0 0 / 0.5) */
```

In the following example, the `rgb()` origin color is again converted into an `hsl()` representation — `hsl(0 100% 50% / 0.8)`. [calc](Web-CSS-Reference-Values-calc--245cca13e0.md) calculations are applied to the `H`, `S`, `L`, and `A` values, and the final output color is the equivalent of `hsl(60 80% 30% / 0.7)` in the sRGB color space: `color(srgb 0.72 0.72 0.08 / 0.7)`.

```css
hsl(from rgb(255 0 0 / 0.8) calc(h + 60) calc(s - 20) calc(l - 10) / calc(alpha - 0.1))
```

> [!NOTE]
> Because the origin color channel values are resolved to `<number>` values, you have to add numbers to them when using them in calculations, even in cases where a channel would normally accept `<percentage>`, `<angle>`, or other value types. Adding a `<percentage>` to a `<number>`, for example, doesn't work.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

## Examples

### Using hsl() with conic-gradient()

The `hsl()` function works well with [`conic-gradient()`](Web-CSS-Reference-Values-gradient-conic-gradient--45c4b20f8d.md) as both deal with angles.

```html hidden
<div></div>
```

#### CSS

```css
div {
  width: 100px;
  height: 100px;
  background: conic-gradient(
    hsl(360 100% 50%),
    hsl(315 100% 50%),
    hsl(270 100% 50%),
    hsl(225 100% 50%),
    hsl(180 100% 50%),
    hsl(135 100% 50%),
    hsl(90 100% 50%),
    hsl(45 100% 50%),
    hsl(0 100% 50%)
  );
  clip-path: circle(closest-side);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

### Using relative colors with hsl()

This example styles three [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements with different background colors. The middle one is given the unmodified `--base-color`, while the left and right ones are given lightened and darkened variants of that `--base-color`.

These variants are defined using relative colors — the `--base-color` [custom property](Web-CSS-Reference-Properties--bc5a3da729.md) is passed into an `hsl()` function, and the output color has its lightness channel modified to achieve the desired effect via a `calc()` function, while the hue and saturation are left unchanged. The lightened color has 20% added to the lightness channel, and the darkened color has 20% subtracted from it.

```html hidden
<div id="container">
  <div class="item" id="one"></div>
  <div class="item" id="two"></div>
  <div class="item" id="three"></div>
</div>
```

#### CSS

```css hidden
#container {
  display: flex;
  width: 100vw;
  height: 100vh;
  box-sizing: border-box;
}

.item {
  flex: 1;
  margin: 20px;
}
```

```css
:root {
  --base-color: orange;
}

#one {
  background-color: hsl(from var(--base-color) h s calc(l + 20));
}

#two {
  background-color: var(--base-color);
}

#three {
  background-color: hsl(from var(--base-color) h s calc(l - 20));
}

/* Use @supports to add in support for old syntax that requires % units to
   be specified in lightness calculations */
@supports (color: hsl(from red h s calc(l - 20%))) {
  #one {
    background-color: hsl(from var(--base-color) h s calc(l + 20%));
  }

  #three {
    background-color: hsl(from var(--base-color) h s calc(l - 20%));
  }
}
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

### Legacy syntax: comma-separated values

For legacy reasons, the `hsl()` function accepts a form in which all values are separated using commas.

#### HTML

```html
<div class="space-separated"></div>
<div class="comma-separated"></div>
```

#### CSS

```css
div {
  width: 100px;
  height: 50px;
  margin: 1rem;
}

div.space-separated {
  background-color: hsl(0 100% 50% / 50%);
}

div.comma-separated {
  background-color: hsl(0, 100%, 50%, 0.5);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

### Legacy versus modern syntax

The example demonstrates how the `hsla()` syntax is an alias for `hsl()`; both are supported using both modern and legacy (comma-separated) syntaxes.

#### HTML

```html
<div class="modern">HSL</div>
<div class="legacy">HSL</div>
<div class="modernWithAlpha">HSL</div>
<div class="modernHSLA">HSLA</div>
<div class="legacyHSLA">HSLA</div>
```

#### CSS

```css
div {
  width: 100px;
  min-height: 50px;
  font-family: sans-serif;
  display: flex;
  align-items: center;
  justify-content: center;
}
body {
  display: flex;
  gap: 20px;
}
```

```css
div.modern {
  background-color: hsl(90 80% 50%);
}

div.legacy {
  background-color: hsl(90, 80%, 50%);
}

div.modernWithAlpha {
  background-color: hsl(90 80% 50% / 50%);
}

div.modernHSLA {
  background-color: hsla(90 80% 50% / 50%);
}

div.legacyHSLA {
  background-color: hsla(90, 80%, 50%, 0.5);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/hsl)

## See also

- [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) data type
- [`lch()`](Web-CSS-Reference-Values-color_value-lch--d2e8f46bd9.md) and [`hwb()`](Web-CSS-Reference-Values-color_value-hwb--244577e662.md) color functions
- [Hue interpolation in `color-mix()`](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md)
- [List of all color notations](Web-CSS-Reference-Values-color_value--d48afe8bad.md)
- [Color format converter tool](Web-CSS-Guides-Colors-Color_format_converter--3ffd9b5e2f.md)
- [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)
- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
- [Color picker tool](https://apps.colorjs.io/picker/) by Lea Verou
