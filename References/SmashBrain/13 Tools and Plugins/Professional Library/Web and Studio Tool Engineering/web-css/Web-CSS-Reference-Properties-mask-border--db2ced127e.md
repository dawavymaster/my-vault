---
title: MDN — `mask-border` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e0766d39cc3fd405b44b5cdfee333687e89ddc32539c9d91a4e4f38dea4f6944
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 328
---

# MDN — `mask-border` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [`mask-border-outset` CSS property](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md) · [`mask-border-repeat` CSS property](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md) · [`mask-border-slice` CSS property](Web-CSS-Reference-Properties-mask-border-slice--99381515ce.md) · [`mask-border-source` CSS property](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/mask-border/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.mask-border`

## Reference text

The **`mask-border`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property lets you create a mask along the edge of an element's border.

## Constituent properties

This property is a shorthand for the following CSS properties:

- [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode)
- [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md)
- [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md)
- [mask-border-slice](Web-CSS-Reference-Properties-mask-border-slice--99381515ce.md)
- [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)
- [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)

## Syntax

```css
/* source | slice */
mask-border: url("border-mask.png") 25;

/* source | slice | repeat */
mask-border: url("border-mask.png") 25 space;

/* source | slice | width */
mask-border: url("border-mask.png") 25 / 35px;

/* source | slice | width | outset | repeat | mode */
mask-border: url("border-mask.png") 25 / 35px / 12px space alpha;

/* Global values */
mask-border: inherit;
mask-border: initial;
mask-border: revert;
mask-border: revert-layer;
mask-border: unset;
```

### Values

- `<'mask-border-source'>`
  - : The source image. See [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md).
- `<'mask-border-slice'>`
  - : The dimensions for slicing the source image into regions. Up to four values may be specified. See [mask-border-slice](Web-CSS-Reference-Properties-mask-border-slice--99381515ce.md).
- `<'mask-border-width'>`
  - : The width of the border mask. Up to four values may be specified. See [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md).
- `<'mask-border-outset'>`
  - : The distance of the border mask from the element's outside edge. Up to four values may be specified. See [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md).
- `<'mask-border-repeat'>`
  - : Defines how the edge regions of the source image are adjusted to fit the dimensions of the border mask. Up to two values may be specified. See [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md).
- `<'mask-border-mode'>`
  - : Defines whether the source image is treated as a luminance mask or alpha mask. See [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border)

## Examples

### Setting a bitmap-based mask border

In this example, we will mask an element's border with a diamond pattern. The source for the mask is a ".png" file of 90 by 90 pixels, with three diamonds going vertically and horizontally:

[Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border)

To match the size of a single diamond, we will use a value of 90 divided by 3, or `30`, for slicing the image into corner and edge regions. A repeat value of `round` will make the mask slices fit evenly, i.e., without clipping or gaps.

```html live-sample___mask-border-example
<div class="masked">
  This element is surrounded by a bitmap-based mask border! Pretty neat, isn't
  it?
</div>
```

```css-nolint live-sample___mask-border-example
.masked {
  width: 200px;
  background-color: lavender;
  border: 18px solid salmon;
  padding: 10px;

  -webkit-mask-box-image: url("https://mdn.github.io/shared-assets/images/examples/mask-border-diamonds.png")
    30 fill /          /* slice */
    20px /             /* width */
    1px                /* outset */
    round;             /* repeat */

  mask-border:
    url("https://mdn.github.io/shared-assets/images/examples/mask-border-diamonds.png")
    30 fill /        /* slice */
    20px /           /* width */
    1px              /* outset */
    round;           /* repeat */
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/mask-border)

## See also

- [mask-border-mode](https://developer.mozilla.org/en-US/docs/Web/CSS/mask-border-mode)
- [mask-border-outset](Web-CSS-Reference-Properties-mask-border-outset--a6782b85ad.md)
- [mask-border-repeat](Web-CSS-Reference-Properties-mask-border-repeat--112d80fc8a.md)
- [mask-border-source](Web-CSS-Reference-Properties-mask-border-source--dc3f36ee21.md)
- [mask-border-width](Web-CSS-Reference-Properties-mask-border-width--6ab431c921.md)
