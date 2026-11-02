---
title: MDN — <mask>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 44359c9b8113da3107a2164d43446d58bee957fbe19fe3182c94cc4f56aaa310
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 237
---

# MDN — <mask>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`mask` CSS property](../web-css/Web-CSS-Reference-Properties-mask--77707bece2.md) · [`mask-clip` CSS property](../web-css/Web-CSS-Reference-Properties-mask-clip--be4dd00897.md) · [`mask-composite` CSS property](../web-css/Web-CSS-Reference-Properties-mask-composite--040565f2fa.md) · [`mask-image` CSS property](../web-css/Web-CSS-Reference-Properties-mask-image--54a17646ca.md) · [`mask-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mask-mode--ff5fb97ab3.md) · [`mask-origin` CSS property](../web-css/Web-CSS-Reference-Properties-mask-origin--590c140d46.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/mask/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/mask/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.mask`

## Reference text

The **`<mask>`** [SVG](Web-SVG--08f1599d21.md) element defines a mask for compositing the current object into the background. A mask is used/referenced using the [mask](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/mask) property and CSS [mask-image](../web-css/Web-CSS-Reference-Properties-mask-image--54a17646ca.md) property.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask)

## Attributes

- [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)
  - : This attribute defines the height of the masking area.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `120%`; _Animatable_: **yes**
- [mask-type](Web-SVG-Reference-Attribute-mask-type--4f2882a437.md)
  - : This attribute defines the mask mode for the contents of the `<mask>`.
    _Value type_: `alpha` | `luminance`; _Default value_: `luminance`; _Animatable_: **yes**
- [maskContentUnits](Web-SVG-Reference-Attribute-maskContentUnits--e440a6168a.md)
  - : This attribute defines the coordinate system for the contents of the `<mask>`.
    _Value type_: `userSpaceOnUse` | `objectBoundingBox`; _Default value_: `userSpaceOnUse`; _Animatable_: **yes**
- [maskUnits](Web-SVG-Reference-Attribute-maskUnits--95b31419a4.md)
  - : This attribute defines the coordinate system for attributes [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md) and [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) on the `<mask>`.
    _Value type_: `userSpaceOnUse` | `objectBoundingBox`; _Default value_: `objectBoundingBox`; _Animatable_: **yes**
- [x](Web-SVG-Reference-Attribute-x--a348685381.md)
  - : This attribute defines the x-axis coordinate of the top-left corner of the masking area.
    _Value type_: [**\<coordinate>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `-10%`; _Animatable_: **yes**
- [y](Web-SVG-Reference-Attribute-y--3af3269b37.md)
  - : This attribute defines the y-axis coordinate of the top-left corner of the masking area.
    _Value type_: [**\<coordinate>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `-10%`; _Animatable_: **yes**
- [width](Web-SVG-Reference-Attribute-width--839b83089b.md)
  - : This attribute defines the width of the masking area.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `120%`; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGMaskElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="-10 -10 120 120">
  <rect x="-10" y="-10" width="120" height="120" fill="blue" />
  <mask id="myMask" mask-type="luminance">
    <!-- Everything under a white pixel will be visible -->
    <rect x="0" y="0" width="100" height="100" fill="white" />

    <!-- Everything under a black pixel will be invisible -->
    <path
      d="M10,35 A20,20,0,0,1,50,35 A20,20,0,0,1,90,35 Q90,65,50,95 Q10,65,10,35 Z"
      fill="black" />
  </mask>

  <polygon points="-10,110 110,110 110,-10" fill="orange" />

  <!-- with this mask applied, we "punch" a heart shape hole into the circle -->
  <circle cx="50" cy="50" r="50" fill="purple" mask="url(#myMask)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mask)

## See also

- CSS [mask-type](../web-css/Web-CSS-Reference-Properties-mask-type--4e6627b665.md) property
- Other clipping and masking SVG elements: [clipPath](Web-SVG-Reference-Element-clipPath--cae613e8c3.md)
- Clipping and masking CSS properties: [mask](../web-css/Web-CSS-Reference-Properties-mask--77707bece2.md), [mask-image](../web-css/Web-CSS-Reference-Properties-mask-image--54a17646ca.md), [mask-mode](../web-css/Web-CSS-Reference-Properties-mask-mode--ff5fb97ab3.md), [mask-repeat](../web-css/Web-CSS-Reference-Properties-mask-repeat--9e8fb47f1f.md), [mask-position](../web-css/Web-CSS-Reference-Properties-mask-position--95ae8a9aee.md), [mask-clip](../web-css/Web-CSS-Reference-Properties-mask-clip--be4dd00897.md), [mask-origin](../web-css/Web-CSS-Reference-Properties-mask-origin--590c140d46.md), [mask-composite](../web-css/Web-CSS-Reference-Properties-mask-composite--040565f2fa.md), [mask-size](../web-css/Web-CSS-Reference-Properties-mask-size--2dd52d52ed.md)
