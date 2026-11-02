---
title: MDN — `palette-mix()` CSS function
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette/palette-mix
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ce09c45bd46e5d97d77cf77820daaa8c181a36e97b10a6a9af74071544c0022d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 267
upstream_status:
- experimental
---

# MDN — `palette-mix()` CSS function

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS color values](Web-CSS-Guides-Colors-Color_values--e6ea0167ca.md) · [`@font-palette-values` CSS at-rule](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`font-palette` CSS property](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) · [CSS value functions](Web-CSS-Reference-Values-Functions--3a99218b28.md) · [`<color-interpolation-method>` CSS type](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette/palette-mix) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-palette/palette-mix/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-palette/palette-mix/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-function`
- browser-compat: `css.properties.font-palette.palette-mix_function`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette/palette-mix)

The **`palette-mix()`** [CSS](Web-CSS--2f6ea8623d.md) [function](Web-CSS-Reference-Values-Functions--3a99218b28.md) can be used to create a new [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) value by blending together two `font-palette` values by specified percentages and color interpolation methods.

## Syntax

```css
/* Blending font-defined palettes */
font-palette: palette-mix(in lch, normal, dark)

/* Blending author-defined palettes */
font-palette: palette-mix(in lch, --blues, --yellows)

/* Varying percentage of each palette mixed */
font-palette: palette-mix(in lch, --blues 50%, --yellows 50%)
font-palette: palette-mix(in lch, --blues 70%, --yellows 30%)

/* Varying color interpolation method */
font-palette: palette-mix(in srgb, --blues, --yellows)
font-palette: palette-mix(in hsl, --blues, --yellows)
font-palette: palette-mix(in hsl shorter hue, --blues, --yellows)

```

### Values

Functional notation:

```plain
palette-mix(method, palette1 [p1], palette2 [p2])
```

- `method`
  - : A [&lt;color-interpolation-method&gt;](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) specifying the interpolation color space.
- `palette1`, `palette2`
  - : The [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) values to blend together. These can be _any_ `font-palette` values, including `palette-mix()` functions, `normal`, `dark`, and `light`.
- `p1`, `p2` *[optional]*
  - : [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values between `0%` and `100%` specifying the amount of each palette to mix. They are normalized as follows:
    - If both `p1` and `p2` are omitted, then `p1 = p2 = 50%`.
    - If `p1` is omitted, then `p1 = 100% - p2`.
    - If `p2` is omitted, then `p2 = 100% - p1`.
    - If `p1 = p2 = 0%`, the function is invalid.
    - If `p1 + p2 ≠ 100%`, then `p1' = p1 / (p1 + p2)` and `p2' = p2 / (p1 + p2)`, where `p1'` and `p2'` are the normalization results.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette/palette-mix)

## Examples

### Using `palette-mix()` to blend two palettes

This example shows how to use the `palette-mix()` function to create a new palette by blending two others.

#### HTML

The HTML contains three paragraphs to apply our font information to:

```html
<p class="yellowPalette">Yellow palette</p>
<p class="bluePalette">Blue palette</p>
<p class="mixedPalette">Mixed palette</p>
```

#### CSS

In the CSS, we import a color font from Google Fonts, and define two custom `font-palette` values using the [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) at-rule. We then apply three different `font-palette` values to the paragraphs — `--yellow`, `--blue`, and a new green palette, created using `palette-mix()` to blend the blue and yellow palettes together.

```css
@import "https://fonts.googleapis.com/css2?family=Nabla&display=swap";

@font-palette-values --blue-nabla {
  font-family: "Nabla";
  base-palette: 2; /* this is Nabla's blue palette */
}

@font-palette-values --yellow-nabla {
  font-family: "Nabla";
  base-palette: 7; /* this is Nabla's yellow palette */
}

p {
  font-family: "Nabla", fantasy;
  font-size: 4rem;
  text-align: center;
  margin: 0;
}

.yellowPalette {
  font-palette: --yellow-nabla;
}

.bluePalette {
  font-palette: --blue-nabla;
}

.mixedPalette {
  font-palette: palette-mix(in lch, --blue-nabla 55%, --yellow-nabla 45%);
}
```

#### Result

The output looks like this:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette/palette-mix)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette/palette-mix)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-palette/palette-mix)

## See also

- [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md)
- [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md)
- [color-mix()](Web-CSS-Reference-Values-color_value-color-mix--6943b50432.md)
- [CSS color values](Web-CSS-Guides-Colors-Color_values--e6ea0167ca.md) guide
- [Color space](https://developer.mozilla.org/en-US/docs/Glossary/Color%20space)
