---
title: MDN — `stroke-width` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-width
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b41a911b9a460d980164c06ea0042ec2899cae0b3fc13192178246ccee446217
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 346
---

# MDN — `stroke-width` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`stroke` CSS property](Web-CSS-Reference-Properties-stroke--f64804a01d.md) · [`stroke-dasharray` CSS property](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md) · [`stroke-dashoffset` CSS property](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md) · [`stroke-linecap` CSS property](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-width) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-width/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-width/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.stroke-width`

## Reference text

The **`stroke-width`** [CSS](Web-CSS--2f6ea8623d.md) property defines the width of a stroke applied to the [SVG](../web-svg/Web-SVG--08f1599d21.md) shape. If present, it overrides the element's [stroke-width](../web-svg/Web-SVG-Reference-Attribute-stroke-width--50a3cfeb23.md) attribute.

This property applies to any SVG shape or text-content element (see [stroke-width](../web-svg/Web-SVG-Reference-Attribute-stroke-width--50a3cfeb23.md) for a full list), but as an inherited property, it may be applied to elements such as [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) and still have the intended effect on descendant elements' strokes. If the value evaluates to zero, the stroke is not drawn.

## Syntax

```css
/* Length and percentage values */
stroke-width: 0%;
stroke-width: 1.414px;

/* Global values */
stroke-width: inherit;
stroke-width: initial;
stroke-width: revert;
stroke-width: revert-layer;
stroke-width: unset;
```

### Values

- [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Pixel units are handled the same as SVG units (see `<number>`, above) and font-based lengths such as `em` are calculated with respect to the element's SVG value for the text size; the effects of other length units may depend on the browser.

- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the normalized diagonal of the current SVG viewport, which is calculated as <math><mfrac><msqrt><mrow><msup><mi>&lt;width&gt;</mi><mn>2</mn></msup><mo>+</mo><msup><mi>&lt;height&gt;</mi><mn>2</mn></msup></mrow></msqrt><msqrt><mn>2</mn></msqrt></mfrac></math>.

- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) [Upstream template: non-standard_inline]
  - : A number of SVG units, the size of which defined by the current unit space.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-width)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-width)

## Examples

### Various stroke widths

This example demonstrates various value syntaxes for the `stroke-width` property.

#### HTML

First, we set up five multi-segment paths, all of which use a black stroke with a width of one, and no fill. Each path creates a series of mountain symbols, going from left (a shallow corner angle) to right (an extreme corner angle).

```html
<svg viewBox="0 0 39 30" xmlns="http://www.w3.org/2000/svg">
  <g stroke="black" stroke-width="1" fill="none">
    <path
      d="M1,5 l7   ,-3 l7   ,3
         m2,0 l3.5 ,-3 l3.5 ,3
         m2,0 l2   ,-3 l2   ,3
         m2,0 l0.75,-3 l0.75,3
         m2,0 l0.5 ,-3 l0.5 ,3" />
    <path
      d="M1,8 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
    <path
      d="M1,14 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
    <path
      d="M1,18 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
    <path
      d="M1,26 l7,-3 l7,3 m2,0 l3.5,-3 l3.5,3 m2,0 l2,-3 l2,3 m2,0 l0.75,-3 l0.75,3 m2,0 l0.5,-3 l0.5,3" />
  </g>
</svg>
```

#### CSS

To the first four paths, we apply stroke width values as pairs to show how bare number values and pixel values are functionally equivalent. For the first two paths, the values are `.25` and `.25px`. For the second two paths, the values are `1` and `1px`.

For the fifth and last path, a value of `5%` is applied, thus setting a stroke width that is five percent as wide as the SVG viewport's diagonal measure is long.

```css
path:nth-child(1) {
  stroke-width: 0.25;
}
path:nth-child(2) {
  stroke-width: 0.25px;
}
path:nth-child(3) {
  stroke-width: 1;
}
path:nth-child(4) {
  stroke-width: 1px;
}
path:nth-child(5) {
  stroke-width: 5%;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-width)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-width)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-width)

## See also

- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md)
- [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md)
- [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md)
- [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md)
- [stroke-miterlimit](Web-CSS-Reference-Properties-stroke-miterlimit--6e75d3b483.md)
- [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- SVG [stroke-width](../web-svg/Web-SVG-Reference-Attribute-stroke-width--50a3cfeb23.md) attribute
