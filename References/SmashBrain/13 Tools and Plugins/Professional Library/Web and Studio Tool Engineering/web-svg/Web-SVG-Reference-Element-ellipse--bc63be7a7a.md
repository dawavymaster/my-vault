---
title: MDN — <ellipse>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/ellipse
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dce9946561e0767191f3daa658c5fd9e01e8212727eaa9222f7172b6a2c4c95e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 271
---

# MDN — <ellipse>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md) · [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) · [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md) · [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/ellipse) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/ellipse/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/ellipse/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.ellipse`

## Reference text

The **`<ellipse>`** [SVG](Web-SVG--08f1599d21.md) element is an SVG basic shape, used to create ellipses based on a center coordinate, and both their x and y radius.

> [!NOTE]
> Ellipses are unable to specify the exact orientation of the ellipse (if, for example, you wanted to draw an ellipse tilted at a 45 degree angle), but it can be rotated by using the [transform](Web-SVG-Reference-Attribute-transform--b3403bd6de.md) attribute.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/ellipse)

## Attributes

- [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md)
  - : The x position of the center of the ellipse.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md)
  - : The y position of the center of the ellipse.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md)
  - : The radius of the ellipse on the x axis.
    _Value type_: `auto` | [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md)
  - : The radius of the ellipse on the y axis.
    _Value type_: `auto` | [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md)
  - : This attribute lets specify the total length for the path, in user units.
    _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _none_; _Animatable_: **yes**

> [!NOTE]
> Starting with SVG2 `cx`, `cy`, `rx` and `ry` are _Geometry Properties_, meaning those attributes can also be used as CSS properties for that element.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 200 100" xmlns="http://www.w3.org/2000/svg">
  <ellipse cx="100" cy="50" rx="100" ry="50" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/ellipse)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/ellipse)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/ellipse)

## See also

- Other SVG basic shapes: **[circle](Web-SVG-Reference-Element-circle--f7e216ea62.md)**, [line](Web-SVG-Reference-Element-line--47945d4044.md), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
