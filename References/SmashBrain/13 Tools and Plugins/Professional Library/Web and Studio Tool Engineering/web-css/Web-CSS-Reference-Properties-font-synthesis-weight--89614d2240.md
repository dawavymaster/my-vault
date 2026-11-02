---
title: MDN — `font-synthesis-weight` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-weight
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1d8ba0b440239b17fd2f80624d9e52760db1a86d8a9a4cad91ee8f9cc22e9ad3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — `font-synthesis-weight` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font-synthesis` CSS property](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) · [`font-synthesis-small-caps` CSS property](Web-CSS-Reference-Properties-font-synthesis-small-caps--08d7b10de9.md) · [`font-synthesis-style` CSS property](Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md) · [`font-variant` CSS property](Web-CSS-Reference-Properties-font-variant--9504f1f345.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-weight) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-synthesis-weight/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-synthesis-weight/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.font-synthesis-weight`

## Reference text

The **`font-synthesis-weight`** [CSS](Web-CSS--2f6ea8623d.md) property lets you specify whether or not the browser may synthesize the bold typeface when it is missing in a font family.

It is often convenient to use the shorthand property [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) to control all typeface synthesis values.

## Syntax

```css
/* Keyword values */
font-synthesis-weight: auto;
font-synthesis-weight: none;

/* Global values */
font-synthesis-weight: inherit;
font-synthesis-weight: initial;
font-synthesis-weight: revert;
font-synthesis-weight: revert-layer;
font-synthesis-weight: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : Indicates that the missing bold typeface may be synthesized by the browser if needed.
- `none`
  - : Indicates that the synthesis of the missing bold typeface by the browser is not allowed.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-weight)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-weight)

## Examples

### Disabling synthesis of bold typeface

This example shows turning off synthesis of the bold typeface by the browser in the `Montserrat` font.

#### HTML

```html
<p class="english">
  This is the default <strong>bold typeface</strong> and
  <em>oblique typeface</em>.
</p>

<p class="english no-syn">
  The <strong>bold typeface</strong> is turned off here but not the
  <em>oblique typeface</em>.
</p>
```

#### CSS

```css
@import "https://fonts.googleapis.com/css2?family=Montserrat&display=swap";

.english {
  font-family: "Montserrat", sans-serif;
}
.no-syn {
  font-synthesis-weight: none;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-weight)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-weight)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-weight)

## See also

- [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) shorthand, [font-synthesis-small-caps](Web-CSS-Reference-Properties-font-synthesis-small-caps--08d7b10de9.md), [font-synthesis-style](Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md)
- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style), [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
