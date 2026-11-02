---
title: MDN — `mask-border-repeat` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-repeat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8ffb49fef730a091620c05a795c8d4230ab0fde4d9e6de6f926ef4c88312d1d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 307
---

# MDN — `mask-border-repeat` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`mask-border` CSS property](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) · [`mask-border-outset` CSS property](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md) · [`mask-border-source` CSS property](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md) · [`mask-border-width` CSS property](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-repeat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-repeat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-repeat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.mask-border-repeat`

## Reference text

The **`mask-border-repeat`** [CSS](Web-CSS--2f6ea8623d.md) property specifies how the images for the sides and the middle part of the [mask border image](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) are scaled and tiled.

## Syntax

```css
/* Keyword values */
mask-border-repeat: stretch;
mask-border-repeat: repeat;
mask-border-repeat: round;
mask-border-repeat: space;

/* top and bottom | left and right */
mask-border-repeat: round stretch;

/* Global values */
mask-border-repeat: inherit;
mask-border-repeat: initial;
mask-border-repeat: revert;
mask-border-repeat: revert-layer;
mask-border-repeat: unset;
```

The `mask-border-repeat` property may be specified using one or two values chosen from the list of values below.

- When **one** value is specified, it applies the same behavior on **all four sides**.
- When **two** values are specified, the first applies to the **top and bottom**, the second to the **left and right**.

### Values

- `stretch`
  - : The source image's edge regions are stretched to fill the gap between each border.
- `repeat`
  - : The source image's edge regions are tiled (repeated) to fill the gap between each border. Tiles may be clipped to achieve the proper fit.
- `round`
  - : The source image's edge regions are tiled (repeated) to fill the gap between each border. Tiles may be stretched to achieve the proper fit.
- `space`
  - : The source image's edge regions are tiled (repeated) to fill the gap between each border. Extra space will be distributed in between tiles to achieve the proper fit.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-repeat)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-repeat)

## Examples

### Basic usage

This property doesn't appear to be supported anywhere yet. When it eventually starts to be supported, it will serve to define how the border mask slice will repeat around the border — i.e., will it just repeat, or be scaled slightly so a whole number of slices fits, or be stretched so one slice fits?

```css
mask-border-repeat: round;
```

Chromium-based browsers support an outdated version of this property — `mask-box-image-repeat` — with a prefix:

```css
-webkit-mask-box-image-repeat: round;
```

> [!NOTE]
> The [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) page features a working example (using the out-of-date prefixed border mask properties supported in Chromium), so you can get an idea of the effect.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-repeat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-repeat)

## See also

- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)
- [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode)
- [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md)
- [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)
- [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)
