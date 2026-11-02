---
title: MDN — CSS fonts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ae870fc635f64a23a9886e02e58b9c7772309ff58a5bcb179c8e38d9ac173519
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1009
---

# MDN — CSS fonts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fundamental text and font styling](../learn_web_development/Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md) · [Web fonts](../learn_web_development/Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md) · [CSS performance optimization](../learn_web_development/Learn_web_development-Extensions-Performance-CSS--03b038e299.md) · [CSSFontFeatureValuesRule](../web-api/Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md) · [CSSFontPaletteValuesRule](../web-api/Web-API-CSSFontPaletteValuesRule--402ebf54ef.md) · [CSS Font Loading API](../web-api/Web-API-CSS_Font_Loading_API--c0c5f82278.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/fonts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/fonts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-module`
- spec-urls: `https://drafts.csswg.org/css-fonts/`

## Reference text

The **CSS fonts** module defines font-related properties and how font resources are loaded. It lets you define the style of a font, such as its family, size and weight, and the glyph variants to use when multiple are available for a single character.

A font is a resource file containing the visual representation of characters, mapping character codes to glyphs that represent letters, numbers, punctuation and even emojis of a typeface. A font family is a group of fonts that share common design styles and font properties, with each member of the group providing different ways of displaying the glyphs, varying by stroke weight, slant, or relative width, among other attributes. A font typically represents a single style of a typeface, such as Helvetica that is Bold and Italic. A font family is the complete set of styles. Including such a font in a document or design is done by defining a separate `@font-face` declaration for each font resource.

The properties, at-rules, and descriptors of the CSS fonts module enable the downloading of multiple variations of a font. They also define the font file to use for a particular font characteristic, along with fallback instructions in case a resource fails to load. The CSS font selection mechanism describes the process of matching a given set of CSS font properties to a single font face.

The CSS fonts module also supports variable fonts. Unlike regular fonts, where each style is implemented as a separate font file, variable fonts can contain all styles within a single file. By using a single `@font-face` declaration, you can import a variable font that includes all the styles. Depending on the font, this can include a multitude of font variants. Variable fonts are a part of the OpenType font specification.

## Reference

### Properties

- [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) shorthand
- [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/font-family)
- [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings)
- [font-kerning](Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md)
- [font-language-override](Web-CSS-Reference-Properties-font-language-override--0ef008fab5.md)
- [font-optical-sizing](Web-CSS-Reference-Properties-font-optical-sizing--1cbad0d1e0.md)
- [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md)
- [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md)
- [font-size-adjust](Web-CSS-Reference-Properties-font-size-adjust--fd95e51551.md)
- [font-width](https://developer.mozilla.org/en-US/docs/Web/CSS/font-width) and its legacy alias [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch)
- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style)
- [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)

- [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) shorthand
- [font-synthesis-position](Web-CSS-Reference-Properties-font-synthesis-position--896560c5d6.md)
- [font-synthesis-small-caps](Web-CSS-Reference-Properties-font-synthesis-small-caps--08d7b10de9.md)
- [font-synthesis-style](Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md)
- [font-synthesis-weight](Web-CSS-Reference-Properties-font-synthesis-weight--89614d2240.md)

- [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md) shorthand
- [font-variant-alternates](Web-CSS-Reference-Properties-font-variant-alternates--698e7c353f.md)
- [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md)
- [font-variant-east-asian](Web-CSS-Reference-Properties-font-variant-east-asian--112d15b50d.md)
- [font-variant-emoji](Web-CSS-Reference-Properties-font-variant-emoji--7c46895d78.md)
- [font-variant-ligatures](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)
- [font-variant-numeric](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md)
- [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md)
- [font-variation-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-variation-settings)

### At-rules and descriptors

- At-rule: [@font-face](Web-CSS-Reference-At-rules--font-face--05d0f97d61.md)
  - : Descriptors:
    - [ascent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/ascent-override)
    - [descent-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/descent-override)
    - [font-display](Web-CSS-Reference-At-rules--font-face-font-display--a1bf015401.md)
    - [font-family](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/font-family)
    - [font-feature-settings](Web-CSS-Reference-At-rules--font-face-font-feature-settings--a0c4710707.md)
    - [font-width](Web-CSS-Reference-At-rules--font-face-font-width--5dbac628c9.md) and its legacy alias [font-stretch](Web-CSS-Reference-At-rules--font-face-font-stretch--e9193b29f1.md)
    - [font-style](Web-CSS-Reference-At-rules--font-face-font-style--33d2394e79.md)
    - [font-variation-settings](Web-CSS-Reference-At-rules--font-face-font-variation-settings--68f7a86fef.md)
    - [font-weight](Web-CSS-Reference-At-rules--font-face-font-weight--7ef1ed9f83.md)
    - [line-gap-override](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/line-gap-override)
    - [size-adjust](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face/size-adjust)
    - [src](Web-CSS-Reference-At-rules--font-face-src--d9b4737fbe.md)
    - [unicode-range](Web-CSS-Reference-At-rules--font-face-unicode-range--c102ffd251.md)

The CSS fonts module also defines the `font-language-override`, `font-named-instance`, `font-size`, `subscript-position-override`, `subscript-size-override`, `superscript-position-override`, and `superscript-size-override` descriptors. Currently, no browsers support these features.

- At-rule: [@font-feature-values](Web-CSS-Reference-At-rules--font-feature-values--46a6ee02b0.md)

The CSS fonts module also defines the [font-display](Web-CSS-Reference-At-rules--font-feature-values-font-display--42df9e5522.md) descriptor. Currently, no browsers support this feature.

- At-rule: [@font-palette-values](Web-CSS-Reference-At-rules--font-palette-values--7e95f2d5db.md)
  - : Descriptors:
    - [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md)
    - [font-family](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md)
    - [override-colors](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md)

### Functions

The CSS fonts module defines the `generic()` function. Currently, no browsers support this feature.

### Data types

`font-size` types:

- [absolute-size](Web-CSS-Reference-Values-absolute-size--c81f89cf57.md)
- [relative-size](Web-CSS-Reference-Values-relative-size--c3773eabaa.md)

`font-family` type:

- [generic-family](Web-CSS-Reference-Values-generic-family--c7d07243e6.md)

`font-feature-settings` type:

- [`<feature-tag-value>`](Web-CSS-Reference-Properties-font-feature-settings--294a17bd35.md)

`font-format` type:

- [`<font-format>`](Web-CSS-Reference-At-rules--supports--839e2c398e.md)

`font-stretch` type:

- [`<font-stretch-css3>`](Web-CSS-Reference-Properties-font-stretch--76f0ace965.md)

`font-tech` types:

- [`<color-font-tech>`](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
- [`<font-features-tech>`](Web-CSS-Reference-At-rules--supports--839e2c398e.md)
- [`<font-tech>`](Web-CSS-Reference-At-rules--supports--839e2c398e.md)

`font-variant` types:

- [`<font-variant-css2>`](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)
- [`<east-asian-variant-values>`](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)
- [`<east-asian-width-values>`](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)

`font-variant-ligatures` types:

- [`<common-lig-values>`](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)
- [`<contextual-alt-values>`](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)
- [`<discretionary-lig-values>`](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)
- [`<historical-lig-values>`](Web-CSS-Reference-Properties-font-variant-ligatures--a7d0b61c7c.md)

`font-variant-numeric` types:

- [`<numeric-figure-values>`](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md)
- [`<numeric-fraction-values>`](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md)
- [`<numeric-spacing-values>`](Web-CSS-Reference-Properties-font-variant-numeric--678dd04270.md)

`font-weight` type:

- [`<font-weight-absolute>`](Web-CSS-Reference-Properties-font-weight--d4108eda1d.md)

### Interfaces

- [CSSFontFaceRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSFontFaceRule)
- [CSSFontFeatureValuesRule](../web-api/Web-API-CSSFontFeatureValuesRule--5ff49fe0c2.md)
- [CSSFontPaletteValuesRule](../web-api/Web-API-CSSFontPaletteValuesRule--402ebf54ef.md)

## Guides

- [Learn: Fundamental text and font styling](../learn_web_development/Learn_web_development-Core-Text_styling-Fundamentals--008db71af3.md)
  - : This beginner's learning article covers the basic fundamentals of text and font styling. It covers how to set the font weight, family, and style by using the [font](Web-CSS-Reference-Properties-font--e07e78ca0d.md) shorthand and how to align text and manage line and letter spacing.

- [Learn: Web fonts](../learn_web_development/Learn_web_development-Core-Text_styling-Web_fonts--a6cb462abe.md)
  - : This beginner's learning article explains how to use custom fonts on your web page to allow for more varied and custom text styling.

- [OpenType font features](Web-CSS-Guides-Fonts-OpenType_fonts--401d541763.md)
  - : Font features or variants refer to different glyphs or character styles contained within an OpenType font. These include things like ligatures (special glyphs that combine characters like 'fi' or 'ffl'), kerning (adjustments to the spacing between specific letterform pairings), fractions, numeral styles, and a number of others. These are all referred to as OpenType Features, and are made available to use on the web via specific properties and a low-level control property — [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings). This article provides you with all you need to know about using OpenType font features in CSS.

- [Web Open Font Format (WOFF)](Web-CSS-Guides-Fonts-WOFF--283331399f.md)
  - : WOFF uses a compressed version of the same table-based `sfnt` structure used by TrueType, OpenType, and Open Font Format, but adds metadata and private-use data structures, including predefined fields allowing foundries and vendors to provide license information if desired.

- [Variable fonts](Web-CSS-Guides-Fonts-Variable_fonts--0692330271.md)
  - : This article will help you get started with using variable fonts.

- [Improving font performance](../learn_web_development/Learn_web_development-Extensions-Performance-CSS--03b038e299.md)
  - : This article, part of the CSS performance guide, discusses font loading, loading only the required glyphs, and defining font display behavior with the `font-display` descriptor.

## Related concepts

- [letter-spacing](Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md) CSS property
- [line-height](Web-CSS-Reference-Properties-line-height--51671039c0.md) CSS property
- [text-transform](Web-CSS-Reference-Properties-text-transform--7f83027f0e.md) CSS property

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Fonts)

## See also

- [CSS font loading](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Font_loading) module
- [CSS font loading API](../web-api/Web-API-CSS_Font_Loading_API--c0c5f82278.md)
- [CSS text](Web-CSS-Guides-Text--f85f254c2a.md) module
- [CSS writing modes](Web-CSS-Guides-Writing_modes--02f6b2e351.md) module
