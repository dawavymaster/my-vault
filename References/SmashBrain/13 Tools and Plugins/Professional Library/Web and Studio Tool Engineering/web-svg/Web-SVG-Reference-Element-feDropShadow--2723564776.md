---
title: MDN — <feDropShadow>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDropShadow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff6543720952870ac9ecfd0ac7dd26f8966846dcabbede9a9653f139b44da3dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — <feDropShadow>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) · [dx](Web-SVG-Reference-Attribute-dx--a7f5bf0144.md) · [dy](Web-SVG-Reference-Attribute-dy--3956db6c44.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDropShadow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fedropshadow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/fedropshadow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.feDropShadow`

## Reference text

The **`<feDropShadow>`** [SVG](Web-SVG--08f1599d21.md) filter primitive creates a drop shadow of the input image. It can only be used inside a [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element.

> [!NOTE]
> The drop shadow color and opacity can be changed by using the [flood-color](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-color) and [flood-opacity](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-opacity) presentation attributes.

Like other filter primitives, it handles color components in the `linearRGB` [color space](https://developer.mozilla.org/en-US/docs/Glossary/color%20space) by default. You can use [color-interpolation-filters](Web-SVG-Reference-Attribute-color-interpolation-filters--865b49753c.md) to use `sRGB` instead.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDropShadow)

## Attributes

- [dx](Web-SVG-Reference-Attribute-dx--a7f5bf0144.md): This attribute defines the x offset of the drop shadow.
  _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `2`; _Animatable_: **yes**
- [dy](Web-SVG-Reference-Attribute-dy--3956db6c44.md): This attribute defines the y offset of the drop shadow.
  _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `2`; _Animatable_: **yes**
- [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md)
- [stdDeviation](Web-SVG-Reference-Attribute-stdDeviation--6f51b9a134.md): This attribute defines the standard deviation for the blur operation in the drop shadow.
  _Value type_: [**\<number-optional-number>**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `2`; _Animatable_: **yes**
- [Filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md): [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md), [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

## DOM Interface

This element implements the [SVGFEDropShadowElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDropShadowElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 30 10" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <filter id="shadow">
      <feDropShadow dx="0.2" dy="0.4" stdDeviation="0.2" />
    </filter>
    <filter id="shadow2">
      <feDropShadow dx="0" dy="0" stdDeviation="0.5" flood-color="cyan" />
    </filter>
    <filter id="shadow3">
      <feDropShadow
        dx="-0.8"
        dy="-0.8"
        stdDeviation="0"
        flood-color="pink"
        flood-opacity="0.5" />
    </filter>
  </defs>

  <circle cx="5" cy="50%" r="4" fill="pink" filter="url(#shadow)" />
  <circle cx="15" cy="50%" r="4" fill="pink" filter="url(#shadow2)" />
  <circle cx="25" cy="50%" r="4" fill="pink" filter="url(#shadow3)" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDropShadow)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDropShadow)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feDropShadow)

## See also

- [SVG Filter primitive attributes](Web-SVG-Reference-Attribute--f1085f013b.md) including [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md), [in](Web-SVG-Reference-Attribute-in--ab60e032e2.md), [result](Web-SVG-Reference-Attribute-result--3fb2e6be66.md), [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), and [width](Web-SVG-Reference-Attribute-width--839b83089b.md).
- [SVG presentation attributes](Web-SVG-Reference-Attribute--f1085f013b.md), including [flood-color](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-color), and [flood-opacity](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/flood-opacity).
