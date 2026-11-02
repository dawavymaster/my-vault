---
title: MDN — <tspan>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/tspan
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1758a11a651d189e5bdaf92a2b234bfa944e6857314471a6333c4bf930931e8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — <tspan>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`white-space` CSS property](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [dx](Web-SVG-Reference-Attribute-dx--a7f5bf0144.md) · [dy](Web-SVG-Reference-Attribute-dy--3956db6c44.md) · [rotate](Web-SVG-Reference-Attribute-rotate--7437ac4111.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/tspan) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/tspan/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/tspan/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.tspan`

## Reference text

The **`<tspan>`** [SVG](Web-SVG--08f1599d21.md) element defines a subtext within a [text](Web-SVG-Reference-Element-text--d3ea856586.md) element or another `<tspan>` element. It allows for adjustment of the style and/or position of that subtext as needed.

> [!NOTE]
> The `<tspan>` element does not wrap by default, to make this happen it needs to be styled with the [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) CSS property.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/tspan)

## Attributes

- [x](Web-SVG-Reference-Attribute-x--a348685381.md)
  - : The x coordinate of the starting point of the text baseline, or the x coordinate of each individual glyph if a list of values is provided.
    _Value type_: List of ([**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md)); _Default value_: `0`; _Animatable_: **yes**
- [y](Web-SVG-Reference-Attribute-y--3af3269b37.md)
  - : The y coordinate of the starting point of the text baseline, or the y coordinate of each individual glyph if a list of values is provided.
    _Value type_: List of ([**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md)); _Default value_: `0`; _Animatable_: **yes**
- [dx](Web-SVG-Reference-Attribute-dx--a7f5bf0144.md)
  - : Shifts the text position horizontally from a previous text element, or shifts the position of each individual glyph if a list of values is provided.
    _Value type_: List of ([**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md)); _Default value_: _none_; _Animatable_: **yes**
- [dy](Web-SVG-Reference-Attribute-dy--3956db6c44.md)
  - : Shifts the text position vertically from a previous text element, or shifts the position of each individual glyph if a list of values is provided.
    _Value type_: List of ([**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md)); _Default value_: _none_; _Animatable_: **yes**
- [rotate](Web-SVG-Reference-Attribute-rotate--7437ac4111.md)
  - : Rotates orientation of each individual glyph. Can rotate glyphs individually.
    _Value type_: [**\<list-of-number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**
- [lengthAdjust](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/lengthAdjust)
  - : How the text is stretched or compressed to fit the width defined by the `textLength` attribute.
    _Value type_: `spacing` | `spacingAndGlyphs`; _Default value_: `spacing`; _Animatable_: **yes**
- [textLength](Web-SVG-Reference-Attribute-textLength--3965666c49.md)
  - : A width that the text should be scaled to fit.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _none_; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGTSpanElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTSpanElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 240 40" xmlns="http://www.w3.org/2000/svg">
  <style>
    text {
      font: italic 12px serif;
    }
    tspan {
      font: bold 10px sans-serif;
      fill: red;
    }
  </style>

  <text x="10" y="30" class="small">
    You are
    <tspan>not</tspan>
    a banana!
  </text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/tspan)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/tspan)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/tspan)

## See also

- [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)
