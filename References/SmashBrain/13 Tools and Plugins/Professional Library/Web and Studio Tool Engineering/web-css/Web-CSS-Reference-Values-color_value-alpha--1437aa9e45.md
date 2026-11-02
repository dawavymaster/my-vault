---
title: MDN — `alpha()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b7e394a36059ac48f49af559a31fd526b68b06f6bc93026381c6f7bc5c6c3519
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 566
---

# MDN — `alpha()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) · [Using relative colors](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) · [Custom properties (--*): CSS variables](Web-CSS-Reference-Properties--bc5a3da729.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`:hover` CSS pseudo-class](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/alpha/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color_value/alpha/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.types.color.alpha`

## Reference text

The **`alpha()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) takes an origin [color](Web-CSS-Reference-Values-color_value--d48afe8bad.md) and returns that same color with a modified alpha (transparency) channel. The color components of the origin color are preserved unchanged. The result is in the same color space as the origin color.

## Syntax

```css
/* Replace alpha with a fixed value */
alpha(from red / 50%)
alpha(from var(--my-color) / 80%)

/* Derive alpha relative to the origin color's alpha */
alpha(from var(--my-color) / calc(alpha * 0.5))
```

### Parameters

- `from <color>`
  - : The [relative color](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) syntax keyword `from` followed by any valid [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) value, defining the **origin color**. The color components of the origin color are carried through to the result unchanged; only the alpha channel is affected.

- `/ <alpha-value>`
  - : An [&lt;alpha-value&gt;](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md) specifying the alpha of the output color. This can be a `<number>` between `0` and `1`, a `<percentage>` between `0%` and `100%`, or a [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) expression. Within this value, the keyword **`alpha`** may be used to refer to the alpha channel of the origin color as a `<number>` (where `1.0` is equivalent to `100%`).

### Return value

A color value in the same color space as the origin color, with identical color components and a modified alpha channel value as specified.

## Description

The `alpha()` function is a [relative color](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) function that lets you adjust the transparency of any color without rewriting its other components. This is particularly useful when you need a semi-transparent variant of a design token or custom property color, and you want to derive it automatically from the original rather than maintaining a separate value.

Within the alpha value argument, the component keyword `alpha` resolves to the alpha channel of the origin color as a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) in the range `[0, 1]`. This allows you to express the output alpha relative to the input, for example halving it with `calc(alpha * 0.5)`, or clamping it with `clamp(0.2, alpha, 0.8)`.

Unlike general [relative color syntax](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md) (e.g., `oklch(from ...)`), the `alpha()` function does not expose the individual color channel keywords of the origin color space. It is solely concerned with the alpha channel, keeping the rest of the color intact.

The return value is always in the same color space as the origin color. For example, if the origin color is an [`oklch()`](Web-CSS-Reference-Values-color_value-oklch--6989f29d70.md) color, the result will also be resolved in OKLCh, with the same lightness, chroma, and hue.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha)

## Examples

### Replacing the alpha of a color

In this example, we specify two colors. The second color is defined by passing the first color into the `alpha()` function, setting its alpha channel to a fixed value of `80%` in the process. The two colors are set as the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) of two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements to demonstrate the difference.

```html live-sample___replace-alpha
<div class="box1">Original</div>
<div class="box2">Fixed 80% alpha</div>
```

```css live-sample___replace-alpha
:root {
  --my-color: oklch(60% 0.25 315 / 0.3);

  /* Same color, but with alpha set to 80% */
  --my-color-80: alpha(from var(--my-color) / 80%);
}

.box1 {
  background-color: var(--my-color);
}

.box2 {
  background-color: var(--my-color-80);
}
```

```css hidden live-sample___replace-alpha live-sample___derive-alpha
body {
  font-family: sans-serif;
  display: flex;
  gap: 10%;
  justify-content: center;
}

div {
  width: 40%;
  height: 100px;
  display: flex;
  justify-content: center;
  align-items: center;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha)

### Deriving a semi-transparent variant

This example is very similar to the previous one, except that this time the alpha of the second color is computed as half of the first color's alpha, using the `alpha` component keyword inside a `calc()` expression.

```html live-sample___derive-alpha
<div class="box1">Original</div>
<div class="box2">Derived 50% alpha</div>
```

```css live-sample___derive-alpha
:root {
  --my-color: oklch(60% 0.25 315 / 0.8);

  /* Half the opacity of --my-color */
  --my-color-half-opacity: alpha(from var(--my-color) / calc(alpha * 0.5));
}

.box1 {
  background-color: var(--my-color);
}

.box2 {
  background-color: var(--my-color-half-opacity);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha)

### Fading a color on hover

In this example, an element's background fades to `40%` opacity on [:hover](Web-CSS-Reference-Selectors--hover--6ff31c8f66.md), while the color itself stays the same.

```html live-sample___fade-on-hover
<button class="card">Hover over me</button>
```

```css live-sample___fade-on-hover
:root {
  --brand: oklch(55% 0.22 270);
}

.card {
  background-color: var(--brand);
  color: white;
  padding: 1rem 2rem;
  border: none;
  border-radius: 0.5rem;
  font-size: 1.1rem;
  cursor: pointer;
  transition: background-color 0.3s;
}

.card:hover {
  background-color: alpha(from var(--brand) / 40%);
}
```

```css hidden live-sample___fade-on-hover
body {
  padding: 2rem;
}
```

```css hidden live-sample___replace-alpha live-sample___derive-alpha live-sample___fade-on-hover
@supports not (color: alpha(from red / 50%)) {
  body::before {
    font-family: sans-serif;
    content: "Your browser does not support the CSS alpha() function.";
    background-color: wheat;
    padding: 1rem 0;
    text-align: center;

    z-index: 1;
    position: fixed;
    inset: 30% 0 auto;
  }
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color_value/alpha)

## See also

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type
- [&lt;alpha-value&gt;](Web-CSS-Reference-Values-alpha-value--18d41c1f1b.md) data type
- [Relative color syntax](Web-CSS-Guides-Colors-Using_relative_colors--b82cdf33ee.md)
- [CSS colors](Web-CSS-Guides-Colors--d0bd84cf09.md) module
- [CSS custom properties](Web-CSS-Reference-Properties--bc5a3da729.md) and [var](Web-CSS-Reference-Values-var--5d74ca948d.md)
