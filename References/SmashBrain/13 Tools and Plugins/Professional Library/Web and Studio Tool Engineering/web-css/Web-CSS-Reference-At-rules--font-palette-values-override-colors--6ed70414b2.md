---
title: MDN — `override-colors` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 07354576a768d08f4b4db3cd36813dfefd1b2fcdbb9dda0225afc24c798a5dd8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 270
---

# MDN — `override-colors` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@font-palette-values` CSS at-rule](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`base-palette` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) · [`font-family` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md) · [`font-palette` CSS property](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) · [`<color>` CSS type](Web-CSS-Reference-Values-color_value--d48afe8bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/override-colors/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/override-colors/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.font-palette-values.override-colors`

## Reference text

The **`override-colors`** [CSS](Web-CSS--2f6ea8623d.md) [descriptor](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Descriptor) is used to override colors in the chosen [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) for a color font.

## Syntax

```css
/* basic syntax */
override-colors: <index of color> <color>;

/* using color names */
override-colors: 0 red;

/* using hex-color */
override-colors: 0 #ff0000;

/* using rgb */
override-colors: 0 rgb(255 0 0);

/* overriding multiple colors */
override-colors:
  0 red,
  1 green,
  2 blue;
```

The `override-colors` [descriptor](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Descriptor) takes a comma-separated list of the color index and new color value.

The color index is zero-based and any [color value](Web-CSS-Reference-Values-color_value--d48afe8bad.md) can be used.

For each key-value pair of index and color, the color with the index in the specified [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) will be overwritten. If the color font does not have a color at the specified index, it will be ignored.

### Values

- `[ <integer [0,∞]> <absolute-color-base> ]`
  - : Specifies the index of a color in a [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) and the color to overwrite it with.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors)

## Examples

### Changing colors of emojis

This example shows how to override colors in the [Noto Color Emoji](https://fonts.google.com/noto/specimen/Noto+Color+Emoji) color font to match your site's brand.

#### HTML

```html
<section class="hats">
  <div class="hat">
    <h2>Original Hat</h2>
    <div class="emoji">🎩</div>
  </div>
  <div class="hat">
    <h2>Red Hat</h2>
    <div class="emoji red-hat">🎩</div>
  </div>
</section>
```

#### CSS

```css hidden
.hats {
  display: flex;
  flex-direction: row;
  justify-content: space-around;
}
```

```css
@font-face {
  font-family: "Noto Color Emoji";
  font-style: normal;
  font-weight: normal;
  src: url("https://mdn.github.io/shared-assets/fonts/noto-color-emoji/NotoColorEmoji-Regular.woff2")
    format("woff2");
}

.emoji {
  font-family: "Noto Color Emoji", emoji;
  font-size: 3rem;
}
@font-palette-values --red {
  font-family: "Noto Color Emoji";
  override-colors:
    720 rgb(74 11 0),
    1192 rgb(149 22 1),
    2052 rgb(183 27 1),
    3426 rgb(193 28 1),
    4614 rgb(230 34 1);
}
.red-hat {
  font-palette: --red;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors)

### Changing a color in an alternate base-palette

Using [Rocher Color Font](https://www.harbortype.com/fonts/rocher-color/), this example shows how to override one color in the font.

#### HTML

```html
<h2 class="normal-palette">Normal Palette</h2>
<h2 class="override-palette">Override Palette</h2>
```

#### CSS

```css
@font-face {
  font-family: "Rocher";
  src: url("[path-to-font]/RocherColorGX.woff2") format("woff2");
}
h2 {
  font-family: "Rocher", fantasy;
}
@font-palette-values --override-palette {
  font-family: "Rocher";
  base-palette: 3;
}
@font-palette-values --override-palette {
  font-family: "Rocher";
  base-palette: 3;
  override-colors: 0 rebeccapurple;
}
.normal-palette {
  font-palette: --normal-palette;
}
.override-palette {
  font-palette: --override-palette;
}
```

#### Result

This example shows that in `base-palette` `3`, the color at index 0 is overridden with `rebeccapurple`.

[Source image: Example showing base-palette and base-palette with 1 color overridden](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors/override-base-palette-color.jpg)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/override-colors)

## See also

- [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md)
- [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md)
- [font-family](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md)
- [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md)
- [CSSFontPaletteValuesRule.overrideColors](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontPaletteValuesRule/overrideColors)
