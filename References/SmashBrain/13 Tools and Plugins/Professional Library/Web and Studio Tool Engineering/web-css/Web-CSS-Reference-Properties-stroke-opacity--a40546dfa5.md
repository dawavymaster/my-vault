---
title: MDN — `stroke-opacity` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-opacity
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92ca51f42c1e2443844cc76af6e3118f227458f7388d9cfcaf5b8f14eb630710
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 385
---

# MDN — `stroke-opacity` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`fill-opacity` CSS property](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md) · [`paint-order` CSS property](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md) · [`stroke` CSS property](Web-CSS-Reference-Properties-stroke--f64804a01d.md) · [`stroke-dasharray` CSS property](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md) · [`stroke-dashoffset` CSS property](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-opacity) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-opacity/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-opacity/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.stroke-opacity`

## Reference text

The **`stroke-opacity`** [CSS](Web-CSS--2f6ea8623d.md) property defines the opacity of an [SVG](../web-svg/Web-SVG--08f1599d21.md) shape's stroke. The effect is identical to that of [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity), except it is applied only to the stroke, not to the entire element. If present, it overrides the element's [stroke-opacity](../web-svg/Web-SVG-Reference-Attribute-stroke-opacity--abaa601bdc.md) attribute.

This property applies to SVG shapes and text-content elements (see [stroke-opacity](../web-svg/Web-SVG-Reference-Attribute-stroke-opacity--abaa601bdc.md) for a full list), but as an inherited property, it may be applied to elements such as [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) and still have the intended effect on descendant elements' strokes.

Note that a shape's stroke partially covers the fill of that shape, so a stroke with an opacity less than `1` will show the fill blended with the stroke where they overlap. To avoid this effect, it is possible to apply a global opacity with the [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property or to put the stroke behind the fill with the [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md) attribute.

## Syntax

```css
/* numeric and percentage values */
stroke-opacity: 1;
stroke-opacity: 0.3;
stroke-opacity: 50%;

/* Global values */
stroke-opacity: inherit;
stroke-opacity: initial;
stroke-opacity: revert;
stroke-opacity: revert-layer;
stroke-opacity: unset;
```

### Values

- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : Any real number from 0 to 1, inclusive. A value of `0` makes the stroke completely transparent, and a value of `1` makes it completely opaque. Values outside the range 0 – 1 are clipped to the nearest end of that range; thus, negative values are clipped to `0`.

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : The same as `<number>` (see above), except the allowed range is 0% to 100% and clipping is done with regard to that range.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-opacity)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-opacity)

## Examples

### Various stroke opacities

This example demonstrates basic usage of the `stroke-opacity` property and how, as a shape's stroke partially covers its fill, a stroke with an opacity less than `1` blends with the fill where they overlap.

#### HTML

First, we set up five multi-segment paths, all of which use a black stroke with a width of one, and a `dodgerblue` fill for the subpaths. Each path creates a series of mountain symbols, going from left (a shallow corner angle) to right (an extreme corner angle).

```html
<svg viewBox="0 0 39 36" xmlns="http://www.w3.org/2000/svg">
  <g stroke="black" stroke-width="1" fill="dodgerblue">
    <path
      d="M1,5 l7   ,-3 l7   ,3
         m2,0 l3.5 ,-3 l3.5 ,3
         m2,0 l2   ,-3 l2   ,3
         m2,0 l0.75,-3 l0.75,3
         m2,0 l0.5 ,-3 l0.5 ,3" />
    <path
      d="M1,12 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
    <path
      d="M1,19 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
    <path
      d="M1,26 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
    <path
      d="M1,33 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
  </g>
</svg>
```

#### CSS

To these paths, we apply a successively higher stroke opacity value. For the first four paths, the fill can be seen through the inner half of the stroke path, though it may be difficult to discern for the fourth path. For the fifth and last path, the stroke is fully opaque and so the fill cannot be seen through the stroke.

```css
g path:nth-child(1) {
  stroke-opacity: 0.2;
} /* equiv. 20% */
g path:nth-child(2) {
  stroke-opacity: 0.4;
} /* equiv. 40% */
g path:nth-child(3) {
  stroke-opacity: 0.6;
} /* equiv. 60% */
g path:nth-child(4) {
  stroke-opacity: 0.8;
} /* equiv. 80% */
g path:nth-child(5) {
  stroke-opacity: 1;
} /* equiv. 100% */
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-opacity)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-opacity)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-opacity)

## See also

- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
- [fill-opacity](Web-CSS-Reference-Properties-fill-opacity--33ffc6d0a6.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md)
- [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md)
- [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md)
- [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md)
- [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md)
- [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md)
- SVG [stroke-opacity](../web-svg/Web-SVG-Reference-Attribute-stroke-opacity--abaa601bdc.md) attribute
