---
title: MDN — <rect>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/rect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27b34cf7b7bdc73b3f0f93394dcd7556787d48b310edcf24d339bd1249e54263
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 330
---

# MDN — <rect>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/rect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/rect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/rect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.rect`

## Reference text

The **`<rect>`** [SVG](Web-SVG--08f1599d21.md) element is a [basic SVG shape](Web-SVG-Tutorials-SVG_from_scratch-Basic_shapes--4732225849.md) that draws rectangles, defined by their position, width, and height. The rectangles may have their corners rounded.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/rect)

## Attributes

- [x](Web-SVG-Reference-Attribute-x--a348685381.md)
  - : The x coordinate of the rect.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [y](Web-SVG-Reference-Attribute-y--3af3269b37.md)
  - : The y coordinate of the rect.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [width](Web-SVG-Reference-Attribute-width--839b83089b.md)
  - : The width of the rect.
    _Value type_: `auto` | [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)
  - : The height of the rect.
    _Value type_: `auto` | [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [rx](Web-SVG-Reference-Attribute-rx--a8c81d3d2f.md)
  - : The horizontal corner radius of the rect. Defaults to `ry` if it is specified.
    _Value type_: `auto` | [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [ry](Web-SVG-Reference-Attribute-ry--52c8a3e634.md)
  - : The vertical corner radius of the rect. Defaults to `rx` if it is specified.
    _Value type_: `auto` | [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md)
  - : The total length of the rectangle's perimeter, in user units.
    _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _none_; _Animatable_: **yes**

> [!NOTE]
> Starting with SVG2, `x`, `y`, `width`, `height`, `rx` and `ry` are _Geometry Properties_, meaning those attributes can also be used as CSS properties for that element.

## DOM Interface

This element implements the [SVGRectElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGRectElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 220 100" xmlns="http://www.w3.org/2000/svg">
  <!-- Regular rectangle -->
  <rect width="100" height="100" />

  <!-- Rounded corner rectangle -->
  <rect x="120" width="100" height="100" rx="15" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/rect)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/rect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/rect)

## See also

- [SVG presentation attributes](Web-SVG-Reference-Attribute--f1085f013b.md) including [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) and [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md)
- Other basic SVG shapes: [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md), [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), [line](Web-SVG-Reference-Element-line--47945d4044.md), **[polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon)**, [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)
