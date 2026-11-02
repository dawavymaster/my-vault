---
title: MDN — `x` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/x
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c60decaec7a99e5a47f22466b8a1abae909ae63c0c9cc21e5aedbafd7b47008
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 300
---

# MDN — `x` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Coordinate systems](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`cx` CSS property](Web-CSS-Reference-Properties-cx--e1fdf4c767.md) · [`cy` CSS property](Web-CSS-Reference-Properties-cy--58d58ed69e.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/x) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/x/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/x/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.x`

## Reference text

The **`x`** [CSS](Web-CSS--2f6ea8623d.md) property defines the x-axis coordinate of the top left corner of the SVG [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) shape, [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) image, [foreignObject](../web-svg/Web-SVG-Reference-Element-foreignObject--fac76a5834.md) viewport or nested [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) viewport relative to the nearest `<svg>` ancestor's user [coordinate system](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md). If present, it overrides the element's [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute.

> [!NOTE]
> The `x` property only applies to [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md), [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md), [foreignObject](../web-svg/Web-SVG-Reference-Element-foreignObject--fac76a5834.md), and [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It has no effect on the outermost `<svg>` elements itself, and does not apply to other SVG elements nor to HTML elements or pseudo-elements.

## Syntax

```css
/* length and percentage values */
x: 40px;
x: 40%;

/* Global values */
x: inherit;
x: initial;
x: revert;
x: revert-layer;
x: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md) and [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values denote the x-axis coordinate position of the top left corner of the SVG element container.

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : As an absolute or relative length, it can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the width of the SVG [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md), if declared, otherwise, the percentage refers to the width of the current SVG viewport.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/x)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/x)

## Examples

### Defining the x-axis coordinates of SVG shapes

This example demonstrates the basic use case of `x`, and how the CSS `x` property takes precedence over the `x` attribute.

#### HTML

We include four identical SVG `<rect>` elements; their `x` and [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attributes values are all `10`, meaning the four rectangles are all in the same location, `10px` from the top and left corner of the SVG viewport.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <rect width="100" height="100" x="10" y="10" />
  <rect width="100" height="100" x="10" y="10" />
  <rect width="100" height="100" x="10" y="10" />
  <rect width="100" height="100" x="10" y="10" />
</svg>
```

#### CSS

We style all the rectangles to have a black border and be slightly transparent, so overlapping rectangles are visible. We provide each rectangle with different fill and `x` values.

```css
svg {
  border: 1px solid;
  width: 300px;
}

rect {
  fill: none;
  stroke: black;
  opacity: 0.8;
}

rect:nth-of-type(2) {
  x: 3em;
  fill: red;
}

rect:nth-of-type(3) {
  x: 180px;
  fill: yellow;
}

rect:nth-of-type(4) {
  x: 50%;
  fill: orange;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/x)

The left edges of the rectangles are at `10` (from the attribute), `3em`, `180px`, and `50%`, respectively. The SVG is `300px` wide, so the last rectangle's left side is at the `150px` mark.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/x)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/x)

## See also

- SVG [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute
- Geometry properties: `x`, [cx](Web-CSS-Reference-Properties-cx--e1fdf4c767.md), [cy](Web-CSS-Reference-Properties-cy--58d58ed69e.md), [r](Web-CSS-Reference-Properties-r--4544ff017e.md), [rx](Web-CSS-Reference-Properties-rx--182fe333f5.md), [ry](Web-CSS-Reference-Properties-ry--20b84b7394.md), [y](Web-CSS-Reference-Properties-y--9453ddcb17.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
