---
title: MDN — <linearGradient>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/linearGradient
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e349d0f9825221080cf12821f49c83f06a9a458df7b8f17c7b761e0700cd94f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 366
---

# MDN — <linearGradient>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [gradientTransform](Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md) · [gradientUnits](Web-SVG-Reference-Attribute-gradientUnits--dbaeefe62e.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [spreadMethod](Web-SVG-Reference-Attribute-spreadMethod--58abbd069f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/linearGradient) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/lineargradient/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/lineargradient/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.linearGradient`

## Reference text

The **`<linearGradient>`** [SVG](Web-SVG--08f1599d21.md) element lets authors define linear gradients to apply to other SVG elements.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/linearGradient)

## Attributes

- [gradientUnits](Web-SVG-Reference-Attribute-gradientUnits--dbaeefe62e.md)
  - : This attribute defines the coordinate system for attributes `x1`, `x2`, `y1`, `y2`
    _Value type_: `userSpaceOnUse` | `objectBoundingBox`; _Default value_: `objectBoundingBox`; _Animatable_: **yes**
- [gradientTransform](Web-SVG-Reference-Attribute-gradientTransform--bc96e43137.md)
  - : This attribute provides additional [transformation](Web-SVG-Reference-Attribute-transform--b3403bd6de.md) to the gradient coordinate system.
    _Value type_: [**\<transform-list>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _identity transform_; _Animatable_: **yes**
- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : This attribute defines a reference to another `<linearGradient>` element that will be used as a template.
    _Value type_: [**\<URL>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**
- [spreadMethod](Web-SVG-Reference-Attribute-spreadMethod--58abbd069f.md)
  - : This attribute indicates how the gradient behaves if it starts or ends inside the bounds of the shape containing the gradient.
    _Value type_: `pad` | `reflect` | `repeat`; _Default value_: `pad`; _Animatable_: **yes**
- [x1](Web-SVG-Reference-Attribute-x1--018cc78b07.md)
  - : This attribute defines the x coordinate of the starting point of the vector gradient along which the linear gradient is drawn.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0%`; _Animatable_: **yes**
- [x2](Web-SVG-Reference-Attribute-x2--76475efd83.md)
  - : This attribute defines the x coordinate of the ending point of the vector gradient along which the linear gradient is drawn.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `100%`; _Animatable_: **yes**
- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]*
  - : An [\<IRI>](Web-SVG-Guides-Content_type--09af16a30a.md) reference to another `<linearGradient>` element that will be used as a template.
    _Value type_: [**\<IRI>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**
- [y1](Web-SVG-Reference-Attribute-y1--c395a14be1.md)
  - : This attribute defines the y coordinate of the starting point of the vector gradient along which the linear gradient is drawn.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0%`; _Animatable_: **yes**
- [y2](Web-SVG-Reference-Attribute-y2--80e9e933c4.md)
  - : This attribute defines the y coordinate of the ending point of the vector gradient along which the linear gradient is drawn.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0%`; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGLinearGradientElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGLinearGradientElement) interface.

## Example

### Basic linear gradient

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
    <linearGradient id="myGradient" gradientTransform="rotate(90)">
      <stop offset="5%" stop-color="gold" />
      <stop offset="95%" stop-color="red" />
    </linearGradient>
  </defs>

  <!-- using my linear gradient -->
  <circle cx="5" cy="5" r="4" fill="url('#myGradient')" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/linearGradient)

### Repeating angled gradient

In this example, the two [rect](Web-SVG-Reference-Element-rect--d2d983ef69.md) elements have different aspect ratios, but the angle of the gradient is the same.

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg
  viewBox="0 0 500 500"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <linearGradient
      id="grad"
      x1="0"
      y1="0"
      x2="20"
      y2="20"
      spreadMethod="repeat"
      gradientUnits="userSpaceOnUse">
      <stop offset="50%" stop-color="red" />
      <stop offset="50%" stop-color="gold" />
    </linearGradient>
  </defs>
  <rect width="100%" height="25%" fill="url(#grad)" />
  <rect width="100%" height="65%" fill="url(#grad)" y="30%" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/linearGradient)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/linearGradient)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/linearGradient)
