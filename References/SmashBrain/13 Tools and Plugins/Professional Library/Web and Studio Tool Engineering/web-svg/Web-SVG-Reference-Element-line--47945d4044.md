---
title: MDN — <line>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/line
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4dbd465e054d32435dd4153743113c95e8173633daefcb8ab0ad1be0b43cd146
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — <line>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md) · [x1](Web-SVG-Reference-Attribute-x1--018cc78b07.md) · [x2](Web-SVG-Reference-Attribute-x2--76475efd83.md) · [y1](Web-SVG-Reference-Attribute-y1--c395a14be1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/line) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/line/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/line/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.line`

## Reference text

The **`<line>`** [SVG](Web-SVG--08f1599d21.md) element is an SVG basic shape used to create a line connecting two points.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/line)

## Attributes

- [x1](Web-SVG-Reference-Attribute-x1--018cc78b07.md)
  - : Defines the x-axis coordinate of the line starting point.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [x2](Web-SVG-Reference-Attribute-x2--76475efd83.md)
  - : Defines the x-axis coordinate of the line ending point.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [y1](Web-SVG-Reference-Attribute-y1--c395a14be1.md)
  - : Defines the y-axis coordinate of the line starting point.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [y2](Web-SVG-Reference-Attribute-y2--80e9e933c4.md)
  - : Defines the y-axis coordinate of the line ending point.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md)
  - : Defines the total path length in user units.
    _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _none_; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGLineElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGLineElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <line x1="0" y1="80" x2="100" y2="20" stroke="black" />

  <!-- If you do not specify the stroke
       color the line will not be visible -->
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/line)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/line)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/line)

## See also

- Other SVG basic shapes: [circle](Web-SVG-Reference-Element-circle--f7e216ea62.md), [ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), **[polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline)**, [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
