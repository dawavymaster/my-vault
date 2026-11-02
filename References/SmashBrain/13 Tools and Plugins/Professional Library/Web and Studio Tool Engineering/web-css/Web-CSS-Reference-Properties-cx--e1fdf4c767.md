---
title: MDN — `cx` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fb12f95a9f323d725116c89139639aa94b4f550cc4881f2c3beba02d1131643f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 438
---

# MDN — `cx` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`cy` CSS property](Web-CSS-Reference-Properties-cy--58d58ed69e.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`paint-order` CSS property](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/cx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/cx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.cx`

## Reference text

The **`cx`** [CSS](Web-CSS--2f6ea8623d.md) property defines the x-axis center point of an SVG [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) or [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) element. If present, it overrides the element's [cx](../web-svg/Web-SVG-Reference-Attribute-cx--4a27869856.md) attribute.

> [!NOTE]
> While SVG the [cx](../web-svg/Web-SVG-Reference-Attribute-cx--4a27869856.md) attribute is relevant to the SVG [radialGradient](../web-svg/Web-SVG-Reference-Element-radialGradient--e446ede516.md) element, the `cx` property only applies to [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) and [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to `<radialGradient>` or other SVG elements nor to HTML elements or pseudo-elements.

## Syntax

```css
/* length and percentage values */
cx: 20px;
cx: 20%;

/* Global values */
cx: inherit;
cx: initial;
cx: revert;
cx: revert-layer;
cx: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md) and [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values denote the horizontal center of the circle or ellipse.

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : As an absolute or relative length, it can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type. Negative values are invalid.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the width of the current SVG viewport.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx)

## Examples

### Defining the x-axis coordinate of a circle and ellipse

This example demonstrates the basic use case of `cx`, and how the CSS `cx` property takes precedence over the `cx` attribute.

#### HTML

We include two identical `<circle>` and two identical `<ellipse>` elements in an SVG; their `cx` attribute values are `50` and `150`, respectively.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="30" />
  <circle cx="50" cy="50" r="30" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
</svg>
```

#### CSS

With CSS, we style only the first circle and first ellipse, allowing their twin shapes to use default styles (with [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) defaulting to black). We use the `cx` property to override the value of the SVG [cx](../web-svg/Web-SVG-Reference-Attribute-cx--4a27869856.md) attribute and also give it a `fill` and [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) to differentiate the first shapes in each pair from their twin. The browser renders SVG images as `300px` wide and `150px` tall by default.

```css
svg {
  border: 1px solid;
}

circle:first-of-type {
  cx: 30px;
  fill: lightgreen;
  stroke: black;
}
ellipse:first-of-type {
  cx: 180px;
  fill: pink;
  stroke: black;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx)

The style circle's center is `30px` from the left edge of the SVG viewport and the styled ellipse is `180px` from that edge, as defined in the CSS `cx` property values. The unstyled shapes centers are `50px` and `150px` from the left edge of the SVG viewport, as defined in their SVG `cx` attribute values.

### x-axis coordinates as percentage values

This example demonstrates using percentage values for `cx`.

#### HTML

We use the same markup as the previous example.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="30" />
  <circle cx="50" cy="50" r="30" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
</svg>
```

#### CSS

We use CSS which is similar to the previous example. The only difference is the CSS `cx` property value; in this case, we use percentage values of `30%` for the `<circle>` and `80%` for the `<ellipse>`.

```css
svg {
  border: 1px solid;
}

circle:first-of-type {
  cx: 30%;
  fill: lightgreen;
  stroke: black;
}
ellipse:first-of-type {
  cx: 80%;
  fill: pink;
  stroke: black;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx)

When using percentage values for `cx`, the values are relative to the width of the SVG viewport. Here, the x-axis coordinates of the center of the style circle and ellipse are `30%` and `80%`, respectively, of the width of the current SVG viewport. As the width defaulted to `300px`, the `cx` values are `90px` and `240px` from the SVG viewport's left edge.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cx)

## See also

- SVG [cx](../web-svg/Web-SVG-Reference-Attribute-cx--4a27869856.md) attribute
- Geometry properties: `cx`, [cy](Web-CSS-Reference-Properties-cy--58d58ed69e.md), [r](Web-CSS-Reference-Properties-r--4544ff017e.md), [rx](Web-CSS-Reference-Properties-rx--182fe333f5.md), [ry](Web-CSS-Reference-Properties-ry--20b84b7394.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), [y](Web-CSS-Reference-Properties-y--9453ddcb17.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [radial-gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
