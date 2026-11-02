---
title: MDN — `font-synthesis-small-caps` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 498a01b0c408342adc89abc9b4f83945f926222f1168a47a7af66fd8e2b16430
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — `font-synthesis-small-caps` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CanvasRenderingContext2D: fontVariantCaps property](../web-api/Web-API-CanvasRenderingContext2D-fontVariantCaps--904baf8a4e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font-synthesis` CSS property](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) · [`font-synthesis-style` CSS property](Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md) · [`font-synthesis-weight` CSS property](Web-CSS-Reference-Properties-font-synthesis-weight--89614d2240.md) · [`font-variant` CSS property](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-synthesis-small-caps/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-synthesis-small-caps/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.font-synthesis-small-caps`

## Reference text

The **`font-synthesis-small-caps`** [CSS](Web-CSS--2f6ea8623d.md) property lets you specify whether or not the browser may synthesize small-caps typeface when it is missing in a font family. Small-caps glyphs typically use the form of uppercase letters but are reduced to the size of lowercase letters.

It is often convenient to use the shorthand property [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) to control all typeface synthesis values.

## Syntax

```css
/* Keyword values */
font-synthesis-small-caps: auto;
font-synthesis-small-caps: none;

/* Global values */
font-synthesis-small-caps: inherit;
font-synthesis-small-caps: initial;
font-synthesis-small-caps: revert;
font-synthesis-small-caps: revert-layer;
font-synthesis-small-caps: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : Indicates that the missing small-caps typeface may be synthesized by the browser if needed.
- `none`
  - : Indicates that the synthesis of the missing small-caps typeface by the browser is not allowed.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps)

## Examples

### Disabling synthesis of small-caps typeface

This example shows turning off synthesis of the small-caps typeface by the browser in the `Montserrat` font.

#### HTML

```html
<p class="english">
  These are the default <span class="small-caps">small-caps</span>,
  <strong>bold</strong>, and <em>oblique</em> typefaces.
</p>

<p class="english no-syn">
  The <span class="small-caps">small-caps</span> typeface is turned off here but
  not the <strong>bold</strong> and <em>oblique</em> typefaces.
</p>
```

#### CSS

```css
@import "https://fonts.googleapis.com/css2?family=Montserrat&display=swap";

.english {
  font-family: "Montserrat", sans-serif;
}
.small-caps {
  font-variant: small-caps;
}
.no-syn {
  font-synthesis-small-caps: none;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-small-caps)

## See also

- [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) shorthand, [font-synthesis-style](Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md), [font-synthesis-weight](Web-CSS-Reference-Properties-font-synthesis-weight--89614d2240.md)
- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style), [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-variant-caps](Web-CSS-Reference-Properties-font-variant-caps--aed70880ae.md), [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
- [CanvasRenderingContext2D: fontVariantCaps property](../web-api/Web-API-CanvasRenderingContext2D-fontVariantCaps--904baf8a4e.md)
