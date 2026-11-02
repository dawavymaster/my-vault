---
title: MDN — <pattern>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/pattern
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 808b0b230b1e2579ef23f9daad6810f2b3213466ff277b09dce41e57f1a97731
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 433
---

# MDN — <pattern>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) · [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) · [patternContentUnits](Web-SVG-Reference-Attribute-patternContentUnits--2f9be2b9da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/pattern) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/pattern/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/pattern/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.pattern`

## Reference text

The **`<pattern>`** [SVG](Web-SVG--08f1599d21.md) element defines a graphics object which can be redrawn at repeated x- and y-coordinate intervals ("tiled") to cover an area.

The `<pattern>` is referenced by the [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md) and/or [stroke](Web-SVG-Reference-Attribute-stroke--ddfb30d3e1.md) attributes on other [graphics elements](Web-SVG-Tutorials-SVG_from_scratch-Basic_shapes--4732225849.md) to fill or stroke those elements with the referenced pattern.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/pattern)

## Attributes

- [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)
  - : This attribute determines the height of the pattern tile.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : This attribute reference a template pattern that provides default values for the `<pattern>` attributes.
    _Value type_: [**\<URL>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _none_; _Animatable_: **yes**
- [patternContentUnits](Web-SVG-Reference-Attribute-patternContentUnits--2f9be2b9da.md)
  - : This attribute defines the coordinate system for the contents of the `<pattern>`.
    _Value type_: `userSpaceOnUse` | `objectBoundingBox`; _Default value_: `userSpaceOnUse`; _Animatable_: **yes**

    > [!NOTE]
    > This attribute has no effect if a `viewBox` attribute is specified on the `<pattern>` element.

- [patternTransform](Web-SVG-Reference-Attribute-patternTransform--1d785bd4c8.md)
  - : This attribute contains the definition of an optional additional transformation from the pattern coordinate system onto the target coordinate system.
    _Value type_: **[\<transform-list>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: _identity transform_; _Animatable_: **yes**
- [patternUnits](Web-SVG-Reference-Attribute-patternUnits--8d9990f9c8.md)
  - : This attribute defines the coordinate system for attributes `x`, `y`, `width`, and `height`.
    _Value type_: `userSpaceOnUse` | `objectBoundingBox`; _Default value_: `objectBoundingBox`; _Animatable_: **yes**
- [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md)
  - : This attribute defines how the SVG fragment must be deformed if it is embedded in a container with a different [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).
    _Value type_: (`none` | `xMinYMin` | `xMidYMin` | `xMaxYMin` | `xMinYMid` | `xMidYMid` | `xMaxYMid` | `xMinYMax` | `xMidYMax` | `xMaxYMax`) (`meet` | `slice`)?; _Default value_: `xMidYMid meet`; _Animatable_: **yes**
- [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md)
  - : This attribute defines the bound of the SVG viewport for the pattern fragment.
    _Value type_: **[\<list-of-numbers>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: none; _Animatable_: **yes**
- [width](Web-SVG-Reference-Attribute-width--839b83089b.md)
  - : This attribute determines the width of the pattern tile.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [x](Web-SVG-Reference-Attribute-x--a348685381.md)
  - : This attribute determines the x coordinate shift of the pattern tile.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]*
  - : This attribute references a template pattern that provides default values for the `<pattern>` attributes.
    _Value type_: [**\<URL>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: _none_; _Animatable_: **yes**

    > [!NOTE]
    > For browsers implementing `href`, if both `href` and `xlink:href` are set, `xlink:href` will be ignored and only `href` will be used.

- [y](Web-SVG-Reference-Attribute-y--3af3269b37.md)
  - : This attribute determines the y coordinate shift of the pattern tile.
    _Value type_: [**\<length>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGPatternElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGPatternElement) interface.

## Examples

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 230 100" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <pattern id="star" viewBox="0,0,10,10" width="10%" height="10%">
      <polygon points="0,0 2,5 0,10 5,8 10,10 8,5 10,0 5,2" />
    </pattern>
  </defs>

  <circle cx="50" cy="50" r="50" fill="url(#star)" />
  <circle
    cx="180"
    cy="50"
    r="40"
    fill="none"
    stroke-width="20"
    stroke="url(#star)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/pattern)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/pattern)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/pattern)
