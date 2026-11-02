---
title: MDN — `base-palette` CSS at-rule descriptor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/base-palette
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e1157ace712d1a00948745ac82e1c5e91ef7870451966dbeb6635337b251a3f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — `base-palette` CSS at-rule descriptor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFontPaletteValuesRule: basePalette property](../web-api/Web-API-CSSFontPaletteValuesRule-basePalette--b0a47d4503.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`@font-palette-values` CSS at-rule](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md) · [`font-family` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md) · [`override-colors` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) · [`font-palette` CSS property](Web-CSS-Reference-Properties-font-palette--5982a1f669.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/base-palette) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/base-palette/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/base-palette/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule-descriptor`
- browser-compat: `css.at-rules.font-palette-values.base-palette`

## Reference text

The **`base-palette`** [CSS](Web-CSS--2f6ea8623d.md) [descriptor](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Descriptor) is used to specify the name or index of a pre-defined palette to be used for creating a new palette. If the specified `base-palette` does not exist, then the palette defined at index 0 will be used.

## Syntax

```css
@font-palette-values --one {
  base-palette: 1;
}
```

The `base-palette` [descriptor](https://developer.mozilla.org/en-US/docs/Glossary/CSS_Descriptor) is specified using a zero-based index of the font-maker created palettes.

### Values

- `<index>`
  - : Specifies the index of the pre-defined palette to use.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/base-palette)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/base-palette)

## Examples

### Changing the default palette in a font

Using the [Rocher Color Font](https://www.harbortype.com/fonts/rocher-color/), this example shows two instances of switching the default palette in the font to an alternate palette created by the font-maker.

#### HTML

```html
<h2>default base-palette</h2>
<h2 class="two">base-palette at index 2</h2>
<h2 class="five">base-palette at index 5</h2>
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

@font-palette-values --two {
  font-family: "Rocher";
  base-palette: 2;
}

@font-palette-values --five {
  font-family: "Rocher";
  base-palette: 5;
}

.two {
  font-palette: --two;
}

.five {
  font-palette: --five;
}
```

#### Result

[Source image: Example showing 3 different base-palettes of Rocher color font](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/base-palette/rocher-color-font-alt-base-palettes.jpg)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/base-palette)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values/base-palette)

## See also

- [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md)
- [font-family](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md) descriptor
- [override-colors](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) descriptor
- [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) property
- [CSSFontPaletteValuesRule.basePalette](../web-api/Web-API-CSSFontPaletteValuesRule-basePalette--b0a47d4503.md)
