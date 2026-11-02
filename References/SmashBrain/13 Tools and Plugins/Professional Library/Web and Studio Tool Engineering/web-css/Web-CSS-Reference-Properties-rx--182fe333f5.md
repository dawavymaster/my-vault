---
title: MDN — `rx` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd240f0d48a1acbd09db45577b55033e970a70b948f8edf94b621fbefa4830fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 558
---

# MDN — `rx` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`cx` CSS property](Web-CSS-Reference-Properties-cx--e1fdf4c767.md) · [`cy` CSS property](Web-CSS-Reference-Properties-cy--58d58ed69e.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/rx/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/rx/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.rx`

## Reference text

The **`rx`** [CSS](Web-CSS--2f6ea8623d.md) property defines the x-axis, or horizontal, radius of an SVG [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) and the horizontal curve of the corners of an SVG [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) rectangle. If present, it overrides the shape's [rx](../web-svg/Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md) attribute.

> [!NOTE]
> The `rx` property only applies to [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) and [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG elements or HTML elements or pseudo-elements.

## Syntax

```css
/* Initial value */
rx: auto;

/* Length and percentage values */
rx: 20px;
rx: 20%;

/* Global values */
rx: inherit;
rx: initial;
rx: revert;
rx: revert-layer;
rx: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md), [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md), or `auto` keyword value denotes the horizontal radius of ellipses and the horizontal border-radius of rectangles.

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Absolute or relative lengths can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type. Negative values are invalid.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the width of the current SVG viewport. The used value for a `<rect>` is never more than 50% of the width of the rectangle.

- `auto`
  - : When set or defaulting to `auto`, the `rx` value equals the absolute length value used for [ry](Web-CSS-Reference-Properties-ry--20b84b7394.md). If both `rx` and `ry` have a computed value of `auto`, the used value is `0`.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx)

## Examples

### Creating rounded corners

This example demonstrates creating rectangles with rounded corners by applying the `rx` property to SVG `<rect>` elements.

#### HTML

We include an SVG image with four `<rect>` elements; all the rectangles are the same except for their [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute value, which positions them along the x-axis.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <rect width="50" height="120" y="5" x="5" />
  <rect width="50" height="120" y="5" x="60" />
  <rect width="50" height="120" y="5" x="115" />
  <rect width="50" height="120" y="5" x="170" />
  <rect width="50" height="120" y="5" x="225" />
</svg>
```

#### CSS

With CSS, we set an `rx` value on four of the rectangles:

```css
svg {
  border: 1px solid;
}

rect:nth-of-type(2) {
  rx: 10px;
  fill: red;
}

rect:nth-of-type(3) {
  rx: 2em;
  fill: blue;
}

rect:nth-of-type(4) {
  rx: 5%;
  fill: orange;
}

rect:nth-of-type(5) {
  rx: 80%;
  fill: green;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx)

The first rectangle defaults to `auto`; as all the `ry` values in this example also default to `auto`, the used value of `rx` is `0`. The red and blue rectangles have `10px` and `2em` rounded corners, respectively. As the SVG viewport defaults to 300px by 150px, the orange rectangle's `5%` value creates a `15px` radius. The green rectangle has `rx: 80%` set. However, as the value of `rx` is never more than `50%` of the width of the rectangle, the effect is as if `rx: 50%; ry: 50%` was set.

### Defining the horizontal radius of an ellipse

This basic `<ellipse>` example demonstrates the CSS `rx` property taking precedence over an SVG `rx` attribute to define the shape's horizontal radius.

#### HTML

We include two identical `<ellipse>` elements in an SVG; each with the `rx` attribute set to `20`.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="80" cy="50" rx="20" ry="40" />
  <ellipse cx="80" cy="50" rx="20" ry="40" />
</svg>
```

#### CSS

We only style the first ellipse, letting its twin use default user agent styles (with [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) defaulting to black). The geometric `rx` property overrides the value of the SVG [rx](../web-svg/Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md) attribute. We also set the `fill` and [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) properties to differentiate the styled shape from its twin.

```css
svg {
  border: 1px solid;
}

ellipse:first-of-type {
  rx: 80px;
  fill: magenta;
  stroke: rebeccapurple;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx)

The styled ellipse's horizontal radius is `80px`, as defined in the CSS `rx` property value. The unstyled ellipse's horizontal radius is `20px`, which was defined by the `rx` attribute.

### Ellipse horizontal radius percentage values

This example demonstrates using percentage values for `rx`.

#### HTML

We use the same markup as the previous example.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="80" cy="50" rx="20" ry="40" />
  <ellipse cx="80" cy="50" rx="20" ry="40" />
</svg>
```

#### CSS

The CSS is similar to the previous example, with the only difference being the `rx` property value; in this case, we use a percentage value.

```css
svg {
  border: 1px solid;
}

ellipse:first-of-type {
  rx: 30%;
  fill: magenta;
  stroke: rebeccapurple;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx)

When using percentage values for `rx`, the values are relative to the width of the SVG viewport. Here, the size of the styled ellipse horizontal radius is `30%` of the width of the current SVG viewport. As the width defaulted to `300px`, the `rx` value is `90px`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/rx)

## See also

- Geometry properties: `rx`, [cx](Web-CSS-Reference-Properties-cx--e1fdf4c767.md), [cy](Web-CSS-Reference-Properties-cy--58d58ed69e.md), [r](Web-CSS-Reference-Properties-r--4544ff017e.md), [ry](Web-CSS-Reference-Properties-ry--20b84b7394.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), [y](Web-CSS-Reference-Properties-y--9453ddcb17.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [radial-gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
- SVG [rx](../web-svg/Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md) attribute
