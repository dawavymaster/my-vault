---
title: MDN — `y` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/y
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9cea204833ef2255e02a87314c04b588e5ce18677fb9a5a15cb0dac237f65539
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 317
---

# MDN — `y` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Coordinate systems](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`cx` CSS property](Web-CSS-Reference-Properties-cx--e1fdf4c767.md) · [`cy` CSS property](Web-CSS-Reference-Properties-cy--58d58ed69e.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/y) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/y/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/y/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.y`

## Reference text

The **`y`** [CSS](Web-CSS--2f6ea8623d.md) property defines the y-axis coordinate of the top left corner of the SVG [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) shape, [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) image, [foreignObject](../web-svg/Web-SVG-Reference-Element-foreignObject--fac76a5834.md) viewport and nested [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) viewport relative to the nearest `<svg>` ancestor's user [coordinate system](../web-api/Web-API-CSSOM_view_API-Coordinate_systems--2f5008cfdd.md). If present, it overrides the element's [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute.

> [!NOTE]
> The `y` property only applies to [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md), [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md), [foreignObject](../web-svg/Web-SVG-Reference-Element-foreignObject--fac76a5834.md), and [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) elements nested in an `<svg>`. It has no effect on outermost `<svg>` elements and does not apply to other SVG elements nor to HTML elements or pseudo-elements.

## Syntax

```css
/* length and percentage values */
y: 10px;
y: 10%;

/* Global values */
y: inherit;
y: initial;
y: revert;
y: revert-layer;
y: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md) and [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values denote the y-axis coordinate position of the top left corner of the SVG element.

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : As an absolute or relative length, it can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the height of the SVG [viewBox](../web-svg/Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md), if declared, otherwise, the percentage refers to the height of the current SVG viewport.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/y)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/y)

## Examples

### Defining the y-axis coordinates of SVG shapes

This example demonstrates the basic use case of `y`, and how the CSS `y` property takes precedence over the `y` attribute.

#### HTML

We include four identical SVG `<rect>` elements; their [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) and `y` attributes values are all `10`, meaning the four rectangles are all in the same location, `10px` from the top and left corner of the SVG viewport.

```html
<svg>
  <rect width="40" height="40" x="10" y="10" />
  <rect width="40" height="40" x="10" y="10" />
  <rect width="40" height="40" x="10" y="10" />
  <rect width="40" height="40" x="10" y="10" />
</svg>
```

#### CSS

We style all the rectangles to have a black border and be slightly transparent, so overlapping rectangles are visible. We provide the rectangle with different [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) and `y` values.

```css
svg {
  border: 1px solid;
}

rect {
  fill: none;
  stroke: black;
  opacity: 0.8;
}

rect:nth-of-type(2) {
  y: -20px;
  fill: red;
}

rect:nth-of-type(3) {
  y: 4em;
  fill: yellow;
}

rect:nth-of-type(4) {
  y: 60%;
  fill: orange;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/y)

The top edges of the rectangles are at `10` (from the attribute), `-20px`, `4em`, and `60%`, respectively. The rectangle is `40px` tall, so the `-20px` places half the red rectangle outside the viewport. The SVG is `150px` tall, so the orange rectangle's top side is `90px` from the top of the SVG viewport.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/y)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/y)

## See also

- SVG [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute
- Geometry properties: `y`, [cx](Web-CSS-Reference-Properties-cx--e1fdf4c767.md), [cy](Web-CSS-Reference-Properties-cy--58d58ed69e.md), [r](Web-CSS-Reference-Properties-r--4544ff017e.md), [rx](Web-CSS-Reference-Properties-rx--182fe333f5.md), [ry](Web-CSS-Reference-Properties-ry--20b84b7394.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
