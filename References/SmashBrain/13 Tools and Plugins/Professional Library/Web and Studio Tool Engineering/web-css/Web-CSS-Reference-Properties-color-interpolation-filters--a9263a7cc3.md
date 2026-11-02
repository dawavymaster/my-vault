---
title: MDN — `color-interpolation-filters` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-interpolation-filters
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92ce4938f107477a8eb1adbc79066c4f25bca9330aca2c2e174152e8becf0df4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 225
---

# MDN — `color-interpolation-filters` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`color-interpolation` CSS property](Web-CSS-Reference-Properties-color-interpolation--fdbf06d2b7.md) · [color-interpolation](../web-svg/Web-SVG-Reference-Attribute-color-interpolation--b1030d961d.md) · [color-interpolation-filters](../web-svg/Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-interpolation-filters) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/color-interpolation-filters/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/color-interpolation-filters/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.color-interpolation-filters`

## Reference text

The **`color-interpolation-filters`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the color space for imaging operations performed via SVG filter effects. If explicitly declared, the value of the CSS property overrides any value given in the element's [color-interpolation-filters](../web-svg/Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) attribute.

> [!NOTE]
> The [color-interpolation-filters](../web-svg/Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) property is only relevant to SVG filter operations. It has _no_ effect on filter primitives like [feOffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feOffset), [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage), [feTile](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feTile), and [feFlood](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feFlood), but instead applies to the various filter effect elements (e.g., [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend)); see the SVG [color-interpolation-filters](../web-svg/Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) page for a full list.

> [!NOTE]
> It is important to remember that the SVG [color-interpolation](../web-svg/Web-SVG-Reference-Attribute-color-interpolation--b1030d961d.md) attribute has an initial value of `sRGB`, while `color-interpolation-filters` has an initial value of `linearRGB`. This means, in the default case, filter effect interpolations occur in a different color space than all other color interpolations.

## Syntax

```css
color-interpolation-filters: auto;
color-interpolation-filters: linearRGB;
color-interpolation-filters: sRGB;

/* Global values */
color-interpolation-filters: inherit;
color-interpolation-filters: initial;
color-interpolation-filters: revert;
color-interpolation-filters: revert-layer;
color-interpolation-filters: unset;
```

### Values

This property is specified as one of the following keyword values:

- `linearRGB`
  - : Indicates that color interpolation should occur in the linearized RGB color space as described in [the sRGB specification](https://webstore.iec.ch/en/publication/6169). This is the default property value.
- `sRGB`
  - : Indicates that color interpolation should occur in the gamma-encoded sRGB color space.
- `auto`
  - : Indicates that the user agent can choose either the `sRGB` or `linearRGB` spaces for color interpolation. This option indicates that the author doesn't require that color interpolation occur in a particular color space.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-interpolation-filters)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-interpolation-filters)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-interpolation-filters)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/color-interpolation-filters)

## See also

- [color-interpolation](Web-CSS-Reference-Properties-color-interpolation--fdbf06d2b7.md)
- SVG [color-interpolation-filters](../web-svg/Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) attribute
- [sRGB specification](https://webstore.iec.ch/en/publication/6169)
