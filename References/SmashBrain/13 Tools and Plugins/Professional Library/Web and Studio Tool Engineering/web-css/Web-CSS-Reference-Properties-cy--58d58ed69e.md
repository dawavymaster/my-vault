---
title: MDN — `cy` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d62f254e8e49cd44ca90d20747307a1de197bf0386bc070c40f9073958b187da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 373
---

# MDN — `cy` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [`border-radius` CSS property](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) · [`cx` CSS property](Web-CSS-Reference-Properties-cx--e1fdf4c767.md) · [`fill` CSS property](Web-CSS-Reference-Properties-fill--2112d9f858.md) · [`height` CSS property](Web-CSS-Reference-Properties-height--40f535d07f.md) · [`paint-order` CSS property](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/cy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/cy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.cy`

## Reference text

The **`cy`** [CSS](Web-CSS--2f6ea8623d.md) property defines the y-axis center point of an SVG [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) or [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) elements. If present, it overrides the element's [cy](../web-svg/Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) attribute.

> [!NOTE]
> While the SVG [radialGradient](../web-svg/Web-SVG-Reference-Element-radialGradient--e446ede516.md) element supports the [cy](../web-svg/Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) attribute, the `cy` property only applies to [circle](../web-svg/Web-SVG-Reference-Element-circle--f7e216ea62.md) and [ellipse](../web-svg/Web-SVG-Reference-Element-ellipse--bc63be7a7a.md) elements nested in an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md). This attribute does not apply to `<radialGradient>` or other SVG elements nor to HTML elements or pseudo-elements.

## Syntax

```css
/* length and percentage values */
cy: 3px;
cy: 20%;

/* Global values */
cy: inherit;
cy: initial;
cy: revert;
cy: revert-layer;
cy: unset;
```

### Values

The [length](Web-CSS-Reference-Values-length--3aea6e399e.md) and [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md) values denote the vertical center of the circle or ellipse.

- [length](Web-CSS-Reference-Values-length--3aea6e399e.md)
  - : As an absolute or relative length, it can be expressed in any unit allowed by the CSS [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md) data type. Negative values are invalid.

- [percentage](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : Percentages refer to the height of the current SVG viewport.

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy)

## Examples

### Defining the y-axis coordinate of a circle and ellipse

In this example, we have two identical `<circle>` and two identical `<ellipse>` elements in an SVG; their `cy` attribute values ar `50` and `150`, respectively.

```html
<svg xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="30" />
  <circle cx="50" cy="50" r="30" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
</svg>
```

With CSS, we style only the first circle and first ellipse, allowing their twin shapes to use default styles (with [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md) defaulting to black). We use the `cy` property to override the value of the SVG [cy](../web-svg/Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) attribute and also give it a `fill` and [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md) to differentiate the first shapes in each pair from their twin. The browser renders SVG images as `300px` wide and `150px` tall by default.

```css
svg {
  border: 1px solid;
}

circle:first-of-type {
  cy: 30px;
  fill: lightgreen;
  stroke: black;
}
ellipse:first-of-type {
  cy: 100px;
  fill: pink;
  stroke: black;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy)

The styled circle's center is `30px` from the top edge of the SVG viewport and the styled ellipse is `100px` from that edge, as defined in the CSS `cy` property values. The unstyled shapes centers are both `50px` from the top edge of the SVG viewport, as defined in their SVG `cy` attribute values.

### y-axis coordinates as percentage values

In this example, we use the same markup as the previous example. The only difference is the CSS `cy` property value; in this case, we use percentage values of `30%` and `50%`.

```html hidden
<svg xmlns="http://www.w3.org/2000/svg">
  <circle cx="50" cy="50" r="30" />
  <circle cx="50" cy="50" r="30" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
  <ellipse cx="150" cy="50" rx="20" ry="40" />
</svg>
```

```css
svg {
  border: 1px solid;
}

circle:first-of-type {
  cy: 30%;
  fill: lightgreen;
  stroke: black;
}
ellipse:first-of-type {
  cy: 50%;
  fill: pink;
  stroke: black;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy)

In this case, the y-axis coordinates of the center of the circle and ellipse are `30%` and `50%` of the height of the current SVG viewport, respectively. As the image's height defaulted to `150px`, meaning the `cy` value is the equivalent of `45px` and `120px`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/cy)

## See also

- SVG [cy](../web-svg/Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) attribute
- Geometry properties: `cy`, [cx](Web-CSS-Reference-Properties-cx--e1fdf4c767.md), [r](Web-CSS-Reference-Properties-r--4544ff017e.md), [rx](Web-CSS-Reference-Properties-rx--182fe333f5.md), [ry](Web-CSS-Reference-Properties-ry--20b84b7394.md), [x](Web-CSS-Reference-Properties-x--6a1601bb89.md), [y](Web-CSS-Reference-Properties-y--9453ddcb17.md), [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md), [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
- [fill](Web-CSS-Reference-Properties-fill--2112d9f858.md)
- [stroke](Web-CSS-Reference-Properties-stroke--f64804a01d.md)
- [paint-order](Web-CSS-Reference-Properties-paint-order--fb73b75b85.md)
- [border-radius](Web-CSS-Reference-Properties-border-radius--c4dc916bf2.md) shorthand property
- [radial-gradient](Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md)
- [basic-shape](Web-CSS-Reference-Values-basic-shape--66ab761de4.md) data type
