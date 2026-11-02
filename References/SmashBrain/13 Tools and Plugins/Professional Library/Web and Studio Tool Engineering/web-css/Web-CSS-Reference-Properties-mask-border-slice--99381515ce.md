---
title: MDN — `mask-border-slice` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-slice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e5441e83514f9ac0c634ed9f138b1eb0595dd44bba305ffd8046907ca1b85e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 552
---

# MDN — `mask-border-slice` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`mask-border` CSS property](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) · [`mask-border-outset` CSS property](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md) · [`mask-border-repeat` CSS property](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md) · [`mask-border-source` CSS property](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-slice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-slice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border-slice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.mask-border-slice`

## Reference text

The **`mask-border-slice`** [CSS](Web-CSS--2f6ea8623d.md) property divides the image set by [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md) into regions. These regions are used to form the components of an element's [mask border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md).

## Syntax

```css
/* All sides */
mask-border-slice: 30%;

/* top and bottom | left and right */
mask-border-slice: 10% 30%;

/* top | left and right | bottom */
mask-border-slice: 30 30% 45;

/* top | right | bottom | left */
mask-border-slice: 7 12 14 5;

/* Using the `fill` keyword */
mask-border-slice: 10% fill 7 12;

/* Global values */
mask-border-slice: inherit;
mask-border-slice: initial;
mask-border-slice: revert;
mask-border-slice: revert-layer;
mask-border-slice: unset;
```

The `mask-border-slice` property may be specified using one to four `<number-percentage>` values to represent the position of each image slice. Negative values are invalid; values greater than their corresponding dimension are clamped to `100%`.

- When **one** position is specified, it creates all four slices at the same distance from their respective sides.
- When **two** positions are specified, the first value creates slices measured from the **top and bottom**, the second creates slices measured from the **left and right**.
- When **three** positions are specified, the first value creates a slice measured from the **top**, the second creates slices measured from the **left and right**, the third creates a slice measured from the **bottom**.
- When **four** positions are specified, they create slices measured from the **top**, **right**, **bottom**, and **left** in that order (clockwise).

The optional `fill` value, if used, can be placed anywhere in the declaration.

### Values

- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : Represents an edge offset in _pixels_ for raster images and _coordinates_ for vector images. For vector images, the number is relative to the element's size, not the size of the source image, so percentages are generally preferable in these cases.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Represents an edge offset as a percentage of the source image's size: the width of the image for horizontal offsets, the height for vertical offsets.
- `fill`
  - : Preserves the middle image region. Its width and height are sized to match the top and left image regions, respectively.

## Description

The slicing process creates nine regions in total: four corners, four edges, and a middle region. Four slice lines, set a given distance from their respective sides, control the size of the regions.

[Source image: The nine regions defined by the border-image or border-image-slice properties](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-slice/border-image-slice.png)

The above diagram illustrates the location of each region.

- Zones 1-4 are corner regions. Each one is used a single time to form the corners of the final border image.
- Zones 5-8 are edge regions. These are [repeated, scaled, or otherwise modified](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md) in the final border image to match the dimensions of the element.
- Zone 9 is the middle region. It is discarded by default, but is used like a background image if the keyword `fill` is set.

The [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md), [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md), and [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md) properties determine how these regions are used to form the final mask border.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-slice)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-slice)

## Examples

### Basic usage

`mask-border-slice` serves to define the size of the slices taken from the source image, and is used to create the border mask.

```css
mask-border-slice: 30 fill;
```

Chromium-based browsers support an outdated version of this property — `mask-box-image-slice` — with a prefix:

```css
-webkit-mask-box-image-slice: 30 fill;
```

> [!NOTE]
> The [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md) page features a working example (using the out-of-date prefixed border mask properties supported in Chromium), so you can get an idea of the effect.

> [!NOTE]
> The fill keyword needs to be included if you want the element's content to be visible.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-slice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border-slice)

## See also

- [mask-border](Web-CSS-Reference-Properties-mask-border--db2ced127e.md)
- [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode)
- [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md)
- [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md)
- [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)
- [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)
- [Illustrated description of the 1-to-4-value syntax](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)
