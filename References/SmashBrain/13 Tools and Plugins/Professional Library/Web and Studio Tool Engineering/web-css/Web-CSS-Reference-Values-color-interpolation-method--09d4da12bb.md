---
title: MDN — `<color-interpolation-method>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color-interpolation-method
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 051be06e6893508188f5d56d853e0d6bc416e573dd509fc4242115ed996a35e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — `<color-interpolation-method>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@color-profile` CSS at-rule](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`color-mix()` CSS function](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md) · [`<dashed-ident>` CSS type](Web-CSS-Reference-Values-dashed-ident--2392119925.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color-interpolation-method) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color-interpolation-method/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/color-interpolation-method/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `['css.types.color.color-mix', 'css.types.color.color.display-p3-linear']`
- spec-urls: `https://drafts.csswg.org/css-color/#interpolation-space`

## Reference text

The **`<color-interpolation-method>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents the [color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) used for interpolation between [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) values. It can be used to override the default interpolation color space for color-related functional notations such as [color-mix()](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md) and [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md).

When interpolating `<color>` values, the interpolation color space defaults to Oklab.

## Syntax

The `<color-interpolation-method>` specifies whether interpolation should use a rectangular color space or a polar color space with an optional hue interpolation method:

```plain
in <rectangular-color-space>
// or
in <polar-color-space>[ <hue-interpolation method>]
```

### Values

- `<rectangular-color-space>`
  - : One of the keywords `srgb`, `srgb-linear`, `display-p3`, `a98-rgb`, `prophoto-rgb`, `rec2020`, `lab`, `oklab`, `xyz`, `xyz-d50`, or `xyz-d65`.

- `<polar-color-space>`
  - : One of the keywords `hsl`, `hwb`, `lch`, or `oklch`.

- [&lt;hue-interpolation-method&gt;](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md) *[optional]*
  - : The algorithm for hue interpolation. It defaults to `shorter hue`.

- `<custom-color-space>`
  - : A [`<dashed-ident>`](Web-CSS-Reference-Values-dashed-ident--2392119925.md) referring to a custom [@color profile](Web-CSS-Reference-At-rules--color-profile--0090a14d5c.md).

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color-interpolation-method)

## Examples

### Comparing interpolation color spaces using gradients

The following example shows the effect of using different interpolation color spaces for [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md).

#### HTML

```html
<div>sRGB:</div>
<div class="gradient srgb"></div>
<div>Oklab:</div>
<div class="gradient oklab"></div>
<div>Oklch (with <code>longer hue</code>):</div>
<div class="gradient oklch-longer"></div>
```

#### CSS

```css
.gradient {
  height: 50px;
  width: 100%;
}
.srgb {
  background-image: linear-gradient(in srgb to right, blue, red);
}
.oklab {
  background-image: linear-gradient(in oklab to right, blue, red);
}
.oklch-longer {
  background-image: linear-gradient(in oklch longer hue to right, blue, red);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color-interpolation-method)

### Color interpolation in repeating gradients

The following example shows how to specify a color space when interpolating colors in repeating gradients.
Three boxes show different types of repeating gradients using the [`repeating-conic-gradient()`](Web-CSS-Reference-Values-gradient-repeating-conic-gradient--2319197a75.md), [`repeating-linear-gradient()`](Web-CSS-Reference-Values-gradient-repeating-linear-gradient--de87d63bc7.md), and [`repeating-radial-gradient()`](Web-CSS-Reference-Values-gradient-repeating-radial-gradient--fe54c7ab70.md) functions.
The first box uses the Lab color space to interpolate between two color values.
The second and third boxes use OkLCh and additionally provide a [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md) to specify how to interpolate between hue values.

#### HTML

```html
<div class="gradient conic">conic</div>
<div class="gradient linear">linear</div>
<div class="gradient radial">radial</div>
```

#### CSS

We used the same two colors in each gradient to demonstrate the different effects of [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md) and [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) on color interpolation in gradients.

```css hidden
.gradient {
  height: 200px;
  width: 200px;
  display: inline-block;
  font-family: monospace;
  margin: 10px;
  font-size: 16px;
}
```

```css
.conic {
  background-image: repeating-conic-gradient(
    in lab,
    burlywood,
    blueviolet 120deg
  );
}

.linear {
  background-image: repeating-linear-gradient(
    in oklch,
    burlywood,
    blueviolet 75px
  );
}

.radial {
  background-image: repeating-radial-gradient(
    in oklch longer hue,
    blueviolet 50px,
    burlywood 100px
  );
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color-interpolation-method)

Comparing the first and second boxes demonstrates the difference of interpolating between two colors in differing color spaces.
Comparing the second and third boxes shows the difference between [hue-interpolation-method](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)s, with the linear gradient using the shorter method (default) and the radial gradient using the longer method.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color-interpolation-method)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/color-interpolation-method)

## See also

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md)
- [&lt;hue-interpolation-method&gt;](Web-CSS-Reference-Values-hue-interpolation-method--d83b1781e1.md)
