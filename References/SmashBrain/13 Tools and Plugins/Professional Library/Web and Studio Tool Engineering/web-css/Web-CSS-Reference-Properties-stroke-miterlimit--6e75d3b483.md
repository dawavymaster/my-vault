---
title: MDN — `stroke-miterlimit` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-miterlimit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98f81ef0d0b000c73f5b5fa930cf9db973920c2cb5838a6a4d91c7ef12949f83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 502
---

# MDN — `stroke-miterlimit` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`stroke` CSS property](Web-CSS-Reference-Properties-stroke--f64804a01d.md) · [`stroke-dasharray` CSS property](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md) · [`stroke-dashoffset` CSS property](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md) · [`stroke-linecap` CSS property](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md) · [`stroke-linejoin` CSS property](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-miterlimit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-miterlimit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/stroke-miterlimit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.stroke-miterlimit`

## Reference text

The **`stroke-miterlimit`** [CSS](Web-CSS--2f6ea8623d.md) property defines a limit on the ratio of the miter length to the [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md) when the shape to be used at the corners of an [SVG](../web-svg/Web-SVG--08f1599d21.md) element's stroked path is a mitered join. If the limit defined by this property is exceeded, the join is converted from `miter` to `bevel`, thus making the corner appear truncated.

This property applies to any SVG corner-generating shape or text-content element (see [stroke-miterlimit](../web-svg/Web-SVG-Reference-Attribute-stroke-miterlimit--581376fd31.md) for a full list), but as an inherited property, it may be applied to elements such as [g](../web-svg/Web-SVG-Reference-Element-g--49134b8073.md) and still have the intended effect on descendant elements' strokes. If present, it overrides the element's [stroke-miterlimit](../web-svg/Web-SVG-Reference-Attribute-stroke-miterlimit--581376fd31.md) attribute.

## Description

When two line segments meet at a sharp angle and `miter` joins have been specified for [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md), or if they default to that value, it is possible for the miter to extend far beyond the thickness of the line stroking the path. The `stroke-miterlimit` ratio is used to define a limit, past which the join is converted from a miter to a bevel.

The ratio of miter length (the distance between the outer tip and the inner corner of the miter) to [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md) is directly related to the angle (theta) between the segments in user space by the formula:

<!-- prettier-ignore-start -->
<math display="block">
  <semantics><mstyle displaystyle="true"><mi>stroke-miterlimit</mi><mo>=</mo><mfrac><mrow><mi>miterLength</mi></mrow><mrow><mi>stroke-width</mi></mrow></mfrac><mo>=</mo><mfrac><mrow><mn>1</mn></mrow><mrow><mrow><mi>sin</mi><mrow><mo>(</mo><mfrac><mrow><mo>θ</mo></mrow><mrow><mn>2</mn></mrow></mfrac><mo>)</mo></mrow></mrow></mrow></mfrac></mstyle><annotation encoding="TeX">\text{stroke-miterlimit} = \frac{\text{miterLength}}{\text{stroke-width}} = \frac{1}{\sin\left(\frac{\theta}{2}\right)}</annotation></semantics>
</math>
<!-- prettier-ignore-end -->

For example, a miter limit of `1.414` converts miters to bevels for a theta value of less than 90 degrees, a limit of `4.0` converts them for a theta less than approximately 29 degrees, and a limit of `10.0` converts them for theta less than approximately 11.5 degrees.

## Syntax

```css
/* number values */
stroke-miterlimit: 1;
stroke-miterlimit: 3.1416;

/* Global values */
stroke-miterlimit: inherit;
stroke-miterlimit: initial;
stroke-miterlimit: revert;
stroke-miterlimit: revert-layer;
stroke-miterlimit: unset;
```

### Values

- [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md)
  - : Any real positive number equal to or greater than `1`; values below that are invalid. The initial value is `4`.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-miterlimit)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-miterlimit)

## Examples

### Various miter limits

This example demonstrates the effect of different values for the `stroke-miterlimit` property.

#### HTML

We set up five multi-segment paths, all of which use a black stroke with a width of one, and no fill. Each path creates a series of mountain symbols, going from left (a shallow corner angle) to right (an extreme corner angle).

```html
<svg viewBox="0 0 39 36" xmlns="http://www.w3.org/2000/svg">
  <g stroke="black" stroke-width="1" fill="none">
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

We apply increasingly large values of `stroke-miterlimit` to the paths, such that for the first path, only the first (leftmost) subpath is mitered; for the second path, the first two subpaths are mitered; and so on until for the fifth path, all five subpaths are mitered.

```css
path:nth-child(1) {
  stroke-miterlimit: 1.1;
}
path:nth-child(2) {
  stroke-miterlimit: 1.4;
}
path:nth-child(3) {
  stroke-miterlimit: 1.9;
}
path:nth-child(4) {
  stroke-miterlimit: 4.2;
}
path:nth-child(5) {
  stroke-miterlimit: 6.1;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-miterlimit)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-miterlimit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/stroke-miterlimit)

## See also

- [stroke-dasharray](Web-CSS-Reference-Properties-stroke-dasharray--564f833c4b.md)
- [stroke-dashoffset](Web-CSS-Reference-Properties-stroke-dashoffset--3ffbf71ecf.md)
- [stroke-linecap](Web-CSS-Reference-Properties-stroke-linecap--f9c429a32f.md)
- [stroke-linejoin](Web-CSS-Reference-Properties-stroke-linejoin--ab588a0cc1.md)
- [stroke-opacity](Web-CSS-Reference-Properties-stroke-opacity--a40546dfa5.md)
- [stroke-width](Web-CSS-Reference-Properties-stroke-width--f33b619d37.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- SVG [stroke-miterlimit](../web-svg/Web-SVG-Reference-Attribute-stroke-miterlimit--581376fd31.md) attribute
