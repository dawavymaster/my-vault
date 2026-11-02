---
title: MDN — <radialGradient>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/radialGradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4e78ea9dd768a5b8affae12a4b170c2a388b67071a51a3db8d3e8898d4818a0c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 443
---

# MDN — <radialGradient>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`radial-gradient()` CSS function](../web-css/Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md) · [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md) · [fr](Web-SVG-Reference-Attribute-fr--8c159858d4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/radialGradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/radialgradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/radialgradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.radialGradient`

## Reference text

The **`<radialGradient>`** [SVG](Web-SVG--08f1599d21.md) element lets authors define radial gradients that can be applied to fill or stroke of graphical elements.

> [!NOTE]
> Don't be confused with CSS [radial-gradient()](../web-css/Web-CSS-Reference-Values-gradient-radial-gradient--a004b97013.md) as CSS gradients can only apply to HTML elements where SVG gradient can only apply to SVG elements.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/radialGradient)

## Attributes

- [cx](Web-SVG-Reference-Attribute-cx--4a27869856.md)
  - : This attribute defines the x coordinate of the end circle of the radial gradient.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `50%`; _Animatable_: **yes**
- [cy](Web-SVG-Reference-Attribute-cy--3c46bd0b95.md)
  - : This attribute defines the y coordinate of the end circle of the radial gradient.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `50%`; _Animatable_: **yes**
- [fr](Web-SVG-Reference-Attribute-fr--8c159858d4.md)
  - : This attribute defines the radius of the start circle of the radial gradient. The gradient will be drawn such that the 0% [gradient stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) is mapped to the perimeter of the start circle.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0%`; _Animatable_: **yes**
- [fx](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fx)
  - : This attribute defines the x coordinate of the start circle of the radial gradient.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: Same as `cx`; _Animatable_: **yes**
- [fy](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/fy)
  - : This attribute defines the y coordinate of the start circle of the radial gradient.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: Same as `cy`; _Animatable_: **yes**
- [gradientUnits](Web-SVG-Reference-Attribute-gradientUnits--dbaeefe62e.md)
  - : This attribute defines the coordinate system for attributes `cx`, `cy`, `r`, `fx`, `fy`, `fr`
    _Value type_: `userSpaceOnUse` | `objectBoundingBox`; _Default value_: `objectBoundingBox`; _Animatable_: **yes**
- [gradientTransform](Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md)
  - : This attribute provides additional [transformation](Web-SVG-Reference-Attribute-transform--b3403bd6de.md) to the gradient coordinate system.
    _Value type_: [**\<transform-list>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _identity transform_; _Animatable_: **yes**
- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : This attribute defines a reference to another `<radialGradient>` element that will be used as a template.
    _Value type_: [**\<URL>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**
- [r](Web-SVG-Reference-Attribute-r--f81fe80790.md)
  - : This attribute defines the radius of the end circle of the radial gradient. The gradient will be drawn such that the 100% [gradient stop](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/stop) is mapped to the perimeter of the end circle.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `50%`; _Animatable_: **yes**
- [spreadMethod](Web-SVG-Reference-Attribute-spreadMethod--58abbd069f.md)
  - : This attribute indicates how the gradient behaves if it starts or ends inside the bounds of the shape containing the gradient.
    _Value type_: `pad` | `reflect` | `repeat`; _Default value_: `pad`; _Animatable_: **yes**
- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]*
  - : An [\<IRI>](Web-SVG-Guides-Content_type--09af16a30a.md) reference to another `<radialGradient>` element that will be used as a template.
    _Value type_: [**\<IRI>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGRadialGradientElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGRadialGradientElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg
  viewBox="0 0 10 10"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <radialGradient id="myGradient">
      <stop offset="10%" stop-color="gold" />
      <stop offset="95%" stop-color="red" />
    </radialGradient>
  </defs>

  <!-- using my radial gradient -->
  <circle cx="5" cy="5" r="4" fill="url('#myGradient')" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/radialGradient)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/radialGradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/radialGradient)
