---
title: MDN — `r` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c8a4d1edb88a0c21a1009e7caf7614a84363f972438d239b0d9815f6f82c3f35
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 509
---

# MDN — `r` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`cx` CSS property](Web-CSS-Reference-Properties-cx--e1fdf4c767.md) · [`cy` CSS property](Web-CSS-Reference-Properties-cy--58d58ed69e.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/r/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/r/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.r`

## Reference text

The **`r`** [CSS](Web-CSS--2f6ea8623d.md) property defines the radius of a circle. It can only be used with the SVG [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) element. If present, it overrides the circle's [r](../web-svg/Web-SVG-Reference-Attribute-r--f81fe80790.md) attribute.

> [!NOTE]
> The `r` property only applies to [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG elements or HTML elements or pseudo-elements.

## Syntax

```css
/* Length and percentage values */
r: 3px;
r: 20%;

/* Global values */
r: inherit;
r: initial;
r: revert;
r: revert-layer;
r: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md) and [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values define the radius of the circle.

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Absolute or relative lengths can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type. Negative values are invalid.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the normalized diagonal of the current SVG viewport, which is calculated as <math><mfrac><msqrt><mrow><msup><mi>&lt;width&gt;</mi><mn>2</mn></msup><mo>+</mo><msup><mi>&lt;height&gt;</mi><mn>2</mn></msup></mrow></msqrt><msqrt><mn>2</mn></msqrt></mfrac></math>.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r)

## Examples

### Defining the radius of a circle

In this example, we have two identical `<circle>` elements in an SVG, each with a `10` radius and the same x- and y-axis coordinates for their center points.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="10" />
  <circle cx="50" cy="50" r="10" />
</svg>
```

With CSS, we style only the first circle, allowing the second circle to use default styles (with [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) defaulting to black). We use the `r` property to override the value of the SVG [r](../web-svg/Web-SVG-Reference-Attribute-r--f81fe80790.md) attribute, giving it a `fill` and [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md). The default size of an SVG is `300px` wide and `150px` tall.

```css
svg {
  border: 1px solid black;
}

circle:first-of-type {
  r: 30px;
  fill: lightgreen;
  stroke: black;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r)

### ViewBox versus viewport pixels

This example contains two SVGs, each with two `<circle>` elements. The second SVG includes a `viewBox` attribute to demonstrate the difference between SVG viewBox and SVG viewports.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="10" />
  <circle cx="50" cy="50" r="10" />
</svg>
<svg viewBox="0 0 200 100" xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="10" />
  <circle cx="50" cy="50" r="10" />
</svg>
```

The CSS is similar to the previous example, with `r: 30px` set, but we set a [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) to ensure the images are both `300px` wide:

```css
svg {
  border: 1px solid black;
  width: 300px;
}

circle:first-of-type {
  r: 30px;
  fill: lightgreen;
  stroke: black;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r)

Because the `viewBox` attribute defines the SVG as 200 SVG coordinate system pixels wide, and the image is scaled up to `300px`, the `30` SVG coordinate pixels are scaled to be rendered as `45` CSS pixels.

### Defining the radius of a circle using percentages

In this example, we use the same markup as the previous example. The only difference is the `r` value; in this case, we use a percentage value.

```html hidden
<svg xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="10" />
  <circle cx="50" cy="50" r="10" />
</svg>
<svg viewBox="0 0 200 100" xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="10" />
  <circle cx="50" cy="50" r="10" />
</svg>
```

```css
svg {
  border: 1px solid black;
  width: 300px;
}

circle:first-of-type {
  r: 30%;
  fill: lightgreen;
  stroke: black;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r)

In both cases, the circle radius is `30%` of the normalized diagonal of the SVG viewport. The radius `r` is equal to <math><mn>0.3</mn><mo>&#xd7;</mo><mfrac><msqrt><mrow><msup><mi>&lt;width&gt;</mi><mn>2</mn></msup><mo>+</mo><msup><mi>&lt;height&gt;</mi><mn>2</mn></msup></mrow></msqrt><msqrt><mn>2</mn></msqrt></mfrac></math>. While the first image is using `300` and `150` CSS pixels and the second is using `200` and `100` SVG view box units, 30% is a proportional value. As a result, the `r` value is the same: `47.43` viewBox units, which resolves to `71.15` CSS pixels.

While the `r` is the same, the center points differ because the second SVG is scaled up by 50%, pushing its center down and to the right by 50%.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/r)

## See also

- Geometry properties: `r`, [cx](Web-CSS-Reference-Properties-cx--e1fdf4c767.md), [cy](Web-CSS-Reference-Properties-cy--58d58ed69e.md), [rx](Web-CSS-Reference-Properties-rx--182fe333f5.md), [ry](Web-CSS-Reference-Properties-ry--20b84b7394.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), [y](Web-CSS-Reference-Properties-y--9453ddcb17.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [radial-gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
- SVG [r](../web-svg/Web-SVG-Reference-Attribute-r--f81fe80790.md) attribute
