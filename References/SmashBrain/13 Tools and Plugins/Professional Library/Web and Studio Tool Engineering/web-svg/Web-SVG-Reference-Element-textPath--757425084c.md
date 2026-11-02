---
title: MDN — <textPath>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c39a75ae9bbed694bcd31e95f3055d479062f2860c443455602e2c91587e014
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — <textPath>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGTextPathElement](../web-api/Web-API-SVGTextPathElement--e6dd1724f3.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [method](Web-SVG-Reference-Attribute-method--c5bd7318d7.md) · [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/textpath/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/textpath/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.textPath`

## Reference text

The **`<textPath>`** [SVG](Web-SVG--08f1599d21.md) element is used to render text along the shape of a [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element.
The text must be enclosed in the `<textPath>` element and its [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) attribute is used to reference the desired `<path>`.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath)

## Attributes

- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : The URL to the path or basic shape on which to render the text. If the `path` attribute is set, `href` has no effect.
    _Value type_: [**\<URL>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**
- [lengthAdjust](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/lengthAdjust)
  - : Where length adjustment should be applied to the text: the space between glyphs, or both the space and the glyphs themselves.
    _Value type_: `spacing` | `spacingAndGlyphs`; _Default value_: `spacing`; _Animatable_: **yes**
- [method](Web-SVG-Reference-Attribute-method--c5bd7318d7.md)
  - : Which method to render individual glyphs along the path.
    _Value type_: `align` | `stretch`; _Default value_: `align`; _Animatable_: **yes**
- [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md) *[experimental]*
  - : The path on which the text should be rendered.
    _Value type_: [**\<path_data>**](Web-SVG-Reference-Attribute-path--124fb9ba48.md); _Default value_: none; _Animatable_: **yes**
- [side](Web-SVG-Reference-Attribute-side--e341af8323.md) *[experimental]*
  - : Which side of the path the text should be rendered.
    _Value type_: `left` | `right`; _Default value_: `left`; _Animatable_: **yes**
- [spacing](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/spacing)
  - : How space between glyphs should be handled.
    _Value type_: `auto` | `exact`; _Default value_: `exact`; _Animatable_: **yes**
- [startOffset](Web-SVG-Reference-Attribute-startOffset--6736e7e2c2.md)
  - : How far the beginning of the text should be offset from the beginning of the path.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [textLength](Web-SVG-Reference-Attribute-textLength--3965666c49.md)
  - : The width of the space into which the text will render.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _auto_; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGTextPathElement](../web-api/Web-API-SVGTextPathElement--e6dd1724f3.md) interface.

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
  <!-- to hide the path, it is usually wrapped in a <defs> element -->
  <!-- <defs> -->
  <path
    id="MyPath"
    fill="none"
    stroke="red"
    d="M10,90 Q90,90 90,45 Q90,10 50,10 Q10,10 10,40 Q10,70 45,70 Q70,70 75,50" />
  <!-- </defs> -->

  <text>
    <textPath href="#MyPath">Quick brown fox jumps over the lazy dog.</textPath>
  </text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/textPath)
