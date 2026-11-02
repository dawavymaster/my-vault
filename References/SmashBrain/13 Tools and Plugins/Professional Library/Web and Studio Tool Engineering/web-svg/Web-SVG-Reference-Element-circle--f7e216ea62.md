---
title: MDN — <circle>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/circle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a72a3449f2a6592a0427b4354245f53a28c95566b1f0e70bccb9f2b559c038f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 217
---

# MDN — <circle>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md) · [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) · [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md) · [r](Web-SVG-Reference-Attribute-r--f81fe80790.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/circle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/circle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/circle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.circle`

## Reference text

The **`<circle>`** [SVG](Web-SVG--08f1599d21.md) element is an [SVG basic shape](Web-SVG-Tutorials-SVG_from_scratch-Basic_shapes--4732225849.md), used to draw circles based on a center point and a radius.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/circle)

## Attributes

- [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md)
  - : The x-axis coordinate of the center of the circle.
    _Value type_: **[\<length>](Web-SVG-Guides-Content_type--09af16a30a.md)** | **[\<percentage>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `0`; _Animatable_: **yes**
- [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md)
  - : The y-axis coordinate of the center of the circle.
    _Value type_: **[\<length>](Web-SVG-Guides-Content_type--09af16a30a.md)** | **[\<percentage>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `0`; _Animatable_: **yes**
- [r](Web-SVG-Reference-Attribute-r--f81fe80790.md)
  - : The radius of the circle. A value lower or equal to zero disables rendering of the circle.
    _Value type_: **[\<length>](Web-SVG-Guides-Content_type--09af16a30a.md)** | **[\<percentage>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: `0`; _Animatable_: **yes**
- [pathLength](Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md)
  - : The total length for the circle's circumference, in user units.
    _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _none_; _Animatable_: **yes**

> [!NOTE]
> Starting with SVG2, `cx`, `cy`, and `r` are _Geometry Properties_, meaning those attributes can also be used as CSS properties for that element.

## DOM Interface

This element implements the [SVGCircleElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGCircleElement) interface.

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
  <circle cx="50" cy="50" r="50" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/circle)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/circle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/circle)

## See also

- Other SVG basic shapes: **[ellipse](Web-SVG-Reference-Element-ellipse--bc63be7a7a.md)**, [line](Web-SVG-Reference-Element-line--47945d4044.md), [polygon](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polygon), [polyline](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/polyline), [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md)
