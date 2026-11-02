---
title: MDN — `font-synthesis-position` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ca608999bc3068ff9c42e6a294d099f83d6bfc29802d9494a4578de1a8001473
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
upstream_status:
- experimental
---

# MDN — `font-synthesis-position` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`font-synthesis` CSS property](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) · [`font-synthesis-style` CSS property](Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md) · [`font-synthesis-weight` CSS property](Web-CSS-Reference-Properties-font-synthesis-weight--89614d2240.md) · [`font-variant` CSS property](Web-CSS-Reference-Properties-font-variant--9504f1f345.md) · [`font-variant-position` CSS property](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-synthesis-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/font-synthesis-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.font-synthesis-position`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position)

The **`font-synthesis-position`** [CSS](Web-CSS--2f6ea8623d.md) property lets you specify whether or not a browser may synthesize the subscript and superscript "position" typefaces when they are missing in a font family, while using [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md) to set the positions.

The **`font-synthesis-position`** property has no effect when using the [sup](../web-html/Web-HTML-Reference-Elements-sup--00a10e9fd8.md) and [sub](../web-html/Web-HTML-Reference-Elements-sub--107e6b3ef8.md) elements.

It is often convenient to use the shorthand property [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) to control all typeface synthesis values.

## Syntax

```css
/* Keyword values */
font-synthesis-position: auto;
font-synthesis-position: none;

/* Global values */
font-synthesis-position: inherit;
font-synthesis-position: initial;
font-synthesis-position: revert;
font-synthesis-position: revert-layer;
font-synthesis-position: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : Indicates that a missing position typeface may be synthesized by the browser if needed.
- `none`
  - : Indicates that the synthesis of a missing position typeface by the browser is not allowed.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position)

## Examples

### Disabling synthesis of position typeface

This example shows turning off synthesis of the superscript and subscript typefaces by the browser in the `Montserrat` font.

#### HTML

```html
<p>
  These are the default position <span class="super">superscript</span>,
  position <span class="sub">subscript</span>, <strong>bold</strong> and
  <em>oblique</em> typefaces.
</p>

<p class="no-syn">
  The positions <span class="super">superscript</span> and
  <span class="sub">subscript</span> typeface is turned off here but not the
  <strong>bold</strong> and <em>oblique</em> typefaces (on browsers that support
  <code>font-synthesis-position</code>).
</p>
```

#### CSS

```css
@import "https://fonts.googleapis.com/css2?family=Montserrat&display=swap";

* {
  font-family: "Montserrat", sans-serif;
}
.super {
  font-variant-position: super;
}
.sub {
  font-variant-position: sub;
}
.no-syn {
  font-synthesis-position: none;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/font-synthesis-position)

## See also

- [font-synthesis](Web-CSS-Reference-Properties-font-synthesis--fb836ba845.md) shorthand, [font-synthesis-style](Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md), [font-synthesis-weight](Web-CSS-Reference-Properties-font-synthesis-weight--89614d2240.md)
- [font-style](https://developer.mozilla.org/en-US/docs/Web/CSS/font-style), [font-variant](Web-CSS-Reference-Properties-font-variant--9504f1f345.md), [font-variant-position](Web-CSS-Reference-Properties-font-variant-position--9971c6abd7.md), [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
