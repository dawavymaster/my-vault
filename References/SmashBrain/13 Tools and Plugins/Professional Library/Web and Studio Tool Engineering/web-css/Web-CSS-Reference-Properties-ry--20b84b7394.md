---
title: MDN — `ry` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f18e9176490b95e76dfc39ee2c243cd81e2cd5e80fc7dbcf52a97f1cac61d173
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 564
---

# MDN — `ry` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`cx` CSS property](Web-CSS-Reference-Properties-cx--e1fdf4c767.md) · [`cy` CSS property](Web-CSS-Reference-Properties-cy--58d58ed69e.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/ry/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/ry/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.ry`

## Reference text

The **`ry`** [CSS](Web-CSS--2f6ea8623d.md) property defines the y-axis, or vertical, radius of an SVG [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) and the vertical curve of the corners of an SVG [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) rectangle. If present, it overrides the shape's [ry](../web-svg/Web-SVG-Reference-Attribute-ry--52c8a3e634.md) attribute.

> [!NOTE]
> The `ry` property only applies to [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) and [rect](../web-svg/Web-SVG-Reference-Element-rect--d2d983ef69.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). It doesn't apply to other SVG elements or HTML elements or pseudo-elements.

## Syntax

```css
/* Initial value */
ry: auto;

/* Length and percentage values */
ry: 30px;
ry: 30%;

/* Global values */
ry: inherit;
ry: initial;
ry: revert;
ry: revert-layer;
ry: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md), [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md), or `auto` keyword value denotes the vertical radius of ellipses and the vertical border-radius of rectangles.

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : Absolute or relative lengths can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type. Negative values are invalid.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the height of the current SVG viewport. The used value for a `<rect>` is never more than 50% of the height of the rectangle.

- `auto`
  - : When set or defaulting to `auto`, the `ry` value equals the absolute length value used for [rx](Web-CSS-Reference-Properties-rx--182fe333f5.md). If both `ry` and `rx` have a computed value of `auto`, the used value is `0`.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry)

## Examples

### Creating rounded corners

This example demonstrates creating rectangles with rounded corners by applying the `ry` property to SVG `<rect>` elements.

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

With CSS, we set an `ry` value on four of the rectangles:

```css
svg {
  border: 1px solid;
}

rect:nth-of-type(2) {
  ry: 10px;
  fill: red;
}

rect:nth-of-type(3) {
  ry: 2em;
  fill: blue;
}

rect:nth-of-type(4) {
  ry: 5%;
  fill: orange;
}

rect:nth-of-type(5) {
  ry: 80%;
  fill: green;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry)

The first rectangle defaults to `auto`; as all the `rx` values in this example also default to `auto`, the used value of `ry` is `0`. The red and blue rectangles have `10px` and `2em` rounded corners, respectively. As the SVG viewport defaults to 300px by 150px, the orange rectangle's `5%` value creates a `7.5px` radius. The green rectangle has `ry: 80%` set. However, as the value of `ry` is never more than `50%` of the height of the rectangle, the effect is as if `ry: 50%; rx: 50%` was set.

### Defining the vertical radius of an ellipse

This basic `<ellipse>` example demonstrates the CSS `ry` property taking precedence over an SVG `ry` attribute to define the shape's vertical radius.

#### HTML

We include two identical `<ellipse>` elements in an SVG; each with the `ry` attribute set to `20`.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="80" cy="50" rx="40" ry="20" />
  <ellipse cx="80" cy="50" rx="40" ry="20" />
</svg>
```

#### CSS

We only style the first ellipse, letting its twin use default user agent styles (with [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) defaulting to black). The geometric `ry` property overrides the value of the SVG [ry](../web-svg/Web-SVG-Reference-Attribute-ry--52c8a3e634.md) attribute. We also set the `fill` and [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) properties to differentiate the styled shape from its twin.

```css
svg {
  border: 1px solid;
}

ellipse:first-of-type {
  ry: 80px;
  fill: magenta;
  stroke: rebeccapurple;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry)

The styled ellipse's vertical radius is `80px`, as defined in the CSS `ry` property value. The unstyled ellipse's vertical radius is `20px`, which was defined by the `ry` attribute.

### Ellipse vertical radius percentage values

This example demonstrates using percentage values for `ry`.

#### HTML

We use the same markup as the previous example.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="80" cy="50" rx="40" ry="20" />
  <ellipse cx="80" cy="50" rx="40" ry="20" />
</svg>
```

#### CSS

The CSS is similar to the previous example, with the only difference being the `ry` property value; in this case, we use a percentage value.

```css
svg {
  border: 1px solid;
}

ellipse:first-of-type {
  ry: 30%;
  fill: magenta;
  stroke: rebeccapurple;
}
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry)

When using percentage values for `ry`, the values are relative to the height of the SVG viewport. Here, the size of the styled ellipse vertical radius is `30%` of the height of the current SVG viewport. As the height defaulted to `150px`, the `ry` value is `45px`, making the ellipse `90px` tall.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/ry)

## See also

- Geometry properties: `ry`, [cx](Web-CSS-Reference-Properties-cx--e1fdf4c767.md), [cy](Web-CSS-Reference-Properties-cy--58d58ed69e.md), [r](Web-CSS-Reference-Properties-r--4544ff017e.md), [rx](Web-CSS-Reference-Properties-rx--182fe333f5.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), [y](Web-CSS-Reference-Properties-y--9453ddcb17.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [radial-gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
- SVG [ry](../web-svg/Web-SVG-Reference-Attribute-ry--52c8a3e634.md) attribute
