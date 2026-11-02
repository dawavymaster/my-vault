---
title: MDN — <symbol>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/symbol
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0d203f84029a9a358e9f20a404848ff32ce0ffa3e0b10d2f39230d0eddc846bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 414
---

# MDN — <symbol>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) · [refX](Web-SVG-Reference-Attribute-refX--a92a082d38.md) · [refY](Web-SVG-Reference-Attribute-refY--58c37f713e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/symbol) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/symbol/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/symbol/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.symbol`

## Reference text

The **`<symbol>`** [SVG](Web-SVG--08f1599d21.md) element is used to define graphical template objects which can be instantiated by a [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) element.

The use of `<symbol>` elements for graphics that are used multiple times in the same document adds structure and semantics. Documents that are rich in structure may be rendered graphically, as speech, or as Braille, and thus promote accessibility.

> [!NOTE]
> A `<symbol>` element itself is not meant to be rendered. Only instances of a `<symbol>` element (i.e., a reference to a `<symbol>` by a [use](Web-SVG-Reference-Element-use--b16e1da4ab.md) element) are rendered. That means that some browsers could refuse to directly display a `<symbol>` element even if the CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property tells otherwise.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/symbol)

## Attributes

- [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)
  - : This attribute determines the height of the symbol.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md)
  - : This attribute defines how the svg fragment must be deformed if it is embedded in a container with a different [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).
    _Value type_: (`none` | `xMinYMin` | `xMidYMin` | `xMaxYMin` | `xMinYMid` | `xMidYMid` | `xMaxYMid` | `xMinYMax` | `xMidYMax` | `xMaxYMax`) (`meet` | `slice`)?; _Default value_: `xMidYMid meet`; _Animatable_: **yes**
- [refX](Web-SVG-Reference-Attribute-refX--a92a082d38.md)
  - : This attribute determines the x coordinate of the reference point of the symbol.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | `left` | `center` | `right`; _Default value_: None; _Animatable_: **yes**
- [refY](Web-SVG-Reference-Attribute-refY--58c37f713e.md)
  - : This attribute determines the y coordinate of the reference point of the symbol.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md) | `top` | `center` | `bottom`; _Default value_: None; _Animatable_: **yes**
- [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md)
  - : This attribute defines the bound of the SVG viewport for the current symbol.
    _Value type_: **[\<list-of-numbers>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: none; _Animatable_: **yes**
- [width](Web-SVG-Reference-Attribute-width--839b83089b.md)
  - : This attribute determines the width of the symbol.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `auto`; _Animatable_: **yes**
- [x](Web-SVG-Reference-Attribute-x--a348685381.md)
  - : This attribute determines the x coordinate of the symbol.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [y](Web-SVG-Reference-Attribute-y--3af3269b37.md)
  - : This attribute determines the y coordinate of the symbol.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md) | [**\<percentage>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGSymbolElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGSymbolElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 80 20" xmlns="http://www.w3.org/2000/svg">
  <!-- Our symbol in its own coordinate system -->
  <symbol id="myDot" width="10" height="10" viewBox="0 0 2 2">
    <circle cx="1" cy="1" r="1" />
  </symbol>

  <!-- A grid to materialize our symbol positioning -->
  <path
    d="M0,10 h80 M10,0 v20 M25,0 v20 M40,0 v20 M55,0 v20 M70,0 v20"
    fill="none"
    stroke="pink" />

  <!-- All instances of our symbol -->
  <use href="#myDot" x="5" y="5" opacity="1.0" />
  <use href="#myDot" x="20" y="5" opacity="0.8" />
  <use href="#myDot" x="35" y="5" opacity="0.6" />
  <use href="#myDot" x="50" y="5" opacity="0.4" />
  <use href="#myDot" x="65" y="5" opacity="0.2" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/symbol)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/symbol)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/symbol)
