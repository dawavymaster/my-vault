---
title: MDN — <text>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/text
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8bc12bf8ae50655e2c85e8fe700fbfcf7634bb0429a43424df04753f256f5c14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 408
---

# MDN — <text>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`white-space` CSS property](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [display](Web-SVG-Reference-Attribute-display--ad1647e7c9.md) · [dx](Web-SVG-Reference-Attribute-dx--a7f5bf0144.md) · [dy](Web-SVG-Reference-Attribute-dy--3956db6c44.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/text) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/text/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/text/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.text`

## Reference text

The **`<text>`** [SVG](Web-SVG--08f1599d21.md) element draws a graphics element consisting of text. It's possible to apply a gradient, pattern, clipping path, mask, or filter to `<text>`, like any other SVG graphics element.

If text is included in SVG not inside of a `<text>` element, it is not rendered. This is different than being hidden by default, as setting the [display](Web-SVG-Reference-Attribute-display--ad1647e7c9.md) property won't show the text.

> [!NOTE]
> The `<text>` element does not wrap by default, to make this happen it needs to be styled with the [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md) CSS property.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/text)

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

This element implements the [SVGTextElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 240 80" xmlns="http://www.w3.org/2000/svg">
  <style>
    .small {
      font: italic 13px sans-serif;
    }
    .heavy {
      font: bold 30px sans-serif;
    }

    /* Note that the color of the text is set with the    *
     * fill property, the color property is for HTML only */
    .Rrrrr {
      font: italic 40px serif;
      fill: red;
    }
  </style>

  <text x="20" y="35" class="small">My</text>
  <text x="40" y="35" class="heavy">cat</text>
  <text x="55" y="55" class="small">is</text>
  <text x="65" y="55" class="Rrrrr">Grumpy!</text>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/text)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/text)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/text)

## See also

- [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)
- [tspan](Web-SVG-Reference-Element-tspan--798788b2ac.md)
