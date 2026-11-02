---
title: MDN — `mask-border-source` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-source
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 267847aedaebac596d3c06c44f49932e4e226051b14eb02072e1855f68800609
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — `mask-border-source` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`mask-border` CSS property](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) · [`mask-border-outset` CSS property](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md) · [`mask-border-repeat` CSS property](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md) · [`mask-border-slice` CSS property](Web-CSS-Reference-Properties-mask-border-slice--99381515ce.md) · [`mask-border-width` CSS property](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-source) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-source/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-source/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.mask-border-source`

## Reference text

The **`mask-border-source`** [CSS](Web-CSS--2f6ea8623d.md) property sets the source image used to create an element's [mask border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md).

The [mask-border-slice](Web-CSS-Reference-Properties-mask-border-slice--99381515ce.md) property is used to divide the source image into regions, which are then dynamically applied to the final mask border.

## Syntax

```css
/* Keyword value */
mask-border-source: none;

/* <image> values */
mask-border-source: url("image.jpg");
mask-border-source: linear-gradient(to top, red, yellow);

/* Global values */
mask-border-source: inherit;
mask-border-source: initial;
mask-border-source: revert;
mask-border-source: revert-layer;
mask-border-source: unset;
```

### Values

- `none`
  - : No mask border is used.
- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
  - : Image reference to use for the mask border.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-source)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-source)

## Examples

### Basic usage

This property doesn't appear to be supported anywhere yet. When it eventually starts to be supported, it will serve to define the source of the border mask.

```css
mask-border-source: url("image.jpg");
```

Chromium-based browsers support an outdated version of this property — `mask-box-image-source` — with a prefix:

```css
-webkit-mask-box-image-source: url("image.jpg");
```

> [!NOTE]
> The [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) page features a working example (using the out-of-date prefixed border mask properties supported in Chromium), so you can get an idea of the effect.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-source)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-source)

## See also

- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)
- [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode)
- [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md)
- [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md)
- [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)
