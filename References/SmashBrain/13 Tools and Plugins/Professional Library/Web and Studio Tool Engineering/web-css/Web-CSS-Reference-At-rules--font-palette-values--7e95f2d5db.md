---
title: MDN — `@font-palette-values` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a5f9eb855c171cbc20350524f749979f7d4c42e11143a356efb0762b271cc1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
---

# MDN — `@font-palette-values` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSFontPaletteValuesRule](../web-api/Web-API-CSSFontPaletteValuesRule--402ebf54ef.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS custom properties (variables)](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`base-palette` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) · [`font-family` CSS at-rule descriptor](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@font-palette-values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.font-palette-values`

## Reference text

The **`@font-palette-values`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) allows you to customize the default values of [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) created by the font-maker.

## Syntax

```css
@font-palette-values --identifier {
  font-family: "Bixa";
}
.my-class {
  font-palette: --identifier;
}
```

The [&lt;dashed-ident&gt;](Web-CSS-Reference-Values-dashed-ident--2392119925.md) is a user-defined identifier, that while it looks like a [CSS custom property](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md) behaves in a different way and is not wrapped in a [CSS var() function](Web-CSS-Reference-Values-var--5d74ca948d.md).

### Descriptors

- [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md)
  - : Specifies the name or index of the base-palette, created by the font-maker, to use.
- [font-family](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md)
  - : Specifies the name of the font family that this palette can be applied to. A `font-family` name is required for the `@font-palette-values` rule to be valid.
- [override-colors](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md)
  - : Specifies the colors in the base palette to override.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values)

## Examples

### Overriding colors in an existing palette

This example shows how you can change some or all of the colors in a color font.

#### HTML

```html
<p>default colors</p>
<p class="alternate">alternate colors</p>
```

#### CSS

```css
@import "https://fonts.googleapis.com/css2?family=Bungee+Spice";
p {
  font-family: "Bungee Spice", fantasy;
  font-size: 2rem;
}
@font-palette-values --Alternate {
  font-family: "Bungee Spice";
  override-colors:
    0 #00ffbb,
    1 #007744;
}
.alternate {
  font-palette: --Alternate;
}
```

#### Result

When overriding colors of the normal or base-palette at index 0 you do not need to declare which base-palette to use. This should only be done when overriding a different base-palette. If you are overriding all the colors then there is also no need to specify the base-palette to use.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@font-palette-values)

## See also

- [font-palette](Web-CSS-Reference-Properties-font-palette--5982a1f669.md) property
- [font-family](Web-CSS-Reference-At-rules--font-palette-values-font-family--44ddd632c0.md) descriptor
- [base-palette](Web-CSS-Reference-At-rules--font-palette-values-base-palette--08647a7a04.md) descriptor
- [override-colors](Web-CSS-Reference-At-rules--font-palette-values-override-colors--6ed70414b2.md) descriptor
- [CSSFontPaletteValuesRule](../web-api/Web-API-CSSFontPaletteValuesRule--402ebf54ef.md)
