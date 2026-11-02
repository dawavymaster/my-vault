---
title: MDN — `mask-border-outset` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-outset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 301bbef77c5d417083f156f1e430703de006c9d06300792ac441e3b0cb87df51
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — `mask-border-outset` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`border-width` CSS property](Web-CSS-Reference-Properties-border-width--de7e6a6114.md) · [`mask-border` CSS property](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) · [`mask-border-repeat` CSS property](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md) · [`mask-border-source` CSS property](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md) · [`mask-border-width` CSS property](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-outset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-outset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-outset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.mask-border-outset`

## Reference text

The **`mask-border-outset`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the distance by which an element's [mask border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) is set out from its border box.

## Syntax

```css
/* <length> value */
mask-border-outset: 1rem;

/* <number> value */
mask-border-outset: 1.5;

/* top and bottom | left and right */
mask-border-outset: 1 1.2;

/* top | left and right | bottom */
mask-border-outset: 30px 2 45px;

/* top | right | bottom | left */
mask-border-outset: 7px 12px 14px 5px;

/* Global values */
mask-border-outset: inherit;
mask-border-outset: initial;
mask-border-outset: revert;
mask-border-outset: revert-layer;
mask-border-outset: unset;
```

The `mask-border-outset` property may be specified as one, two, three, or four values. Each value is a [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) or [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md). Negative values are invalid.

- When **one** value is specified, it applies the same outset to **all four sides**.
- When **two** values are specified, the first outset applies to the **top and bottom**, the second to the **left and right**.
- When **three** values are specified, the first outset applies to the **top**, the second to the **left and right**, the third to the **bottom**.
- When **four** values are specified, the outsets apply to the **top**, **right**, **bottom**, and **left** in that order (clockwise).

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : The size of the mask border outset as a dimension.
- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : The size of the mask border outset as a multiple of the corresponding [border-width](Web-CSS-Reference-Properties-border-width--de7e6a6114.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-outset)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-outset)

## Examples

### Basic usage

This property doesn't appear to be supported anywhere yet. When it eventually starts to be supported, it will serve to move the mask away from the inner edge of the element's border box — you can use it to make the mask start from part way across the border, rather than the inside of it.

```css
mask-border-outset: 1rem;
```

Chromium-based browsers support an outdated version of this property — `mask-box-image-outset` — with a prefix:

```css
-webkit-mask-box-image-outset: 1rem;
```

> [!NOTE]
> The [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) page features a working example (using the out-of-date prefixed border mask properties supported in Chromium), so you can get an idea of the effect.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-outset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-outset)

## See also

- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)
- [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode)
- [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md)
- [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)
- [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)
