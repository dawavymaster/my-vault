---
title: MDN — <use>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/use
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d4b33bd809bb7f3f8d9b60def5a391a05c2eaee87c078b2c45fe72ab7dc7c278
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 719
---

# MDN — <use>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Element: setAttribute() method](../web-api/Web-API-Element-setAttribute--94bc409c95.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [Inheritance](../web-css/Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [`<template>` HTML content template element](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/use) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/use/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/use/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.use`

## Reference text

The **`<use>`** element takes nodes from within an SVG document, and duplicates them somewhere else.
The effect is the same as if the nodes were deeply cloned into a non-exposed DOM, then pasted where the `<use>` element is, much like cloned [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) elements.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/use)

## Attributes

- [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md)
  - : The URL to an element/fragment that needs to be duplicated. See [Usage notes](#usage_notes) for details on common pitfalls.<br/> _Value type_: [**`<URL>`**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**
- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) *[deprecated]*
  - : An [`<IRI>`](Web-SVG-Guides-Content_type--09af16a30a.md) reference to an element/fragment that needs to be duplicated. If both [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) and [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) are present, the value given by [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) is used.<br/> _Value type_: [**`<IRI>`**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: none; _Animatable_: **yes**
    > [!WARNING]
    > Since SVG 2, the [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) attribute is deprecated in favor of [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md). See [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) page for more information.
- [x](Web-SVG-Reference-Attribute-x--a348685381.md)
  - : The x coordinate of an additional final offset transformation applied to the `<use>` element.<br/> _Value type_: [**`<coordinate>`**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [y](Web-SVG-Reference-Attribute-y--3af3269b37.md)
  - : The y coordinate of an additional final offset transformation applied to the `<use>` element.<br/> _Value type_: [**`<coordinate>`**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [width](Web-SVG-Reference-Attribute-width--839b83089b.md)
  - : The width of the `<use>` element.<br/> _Value type_: [**`<length>`**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**
- [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md)
  - : The height of the `<use>` element.<br/> _Value type_: [**`<length>`**](Web-SVG-Guides-Content_type--09af16a30a.md); _Default value_: `0`; _Animatable_: **yes**

> [!NOTE]
> `width`, and `height` have no effect on `<use>` elements, unless the element referenced has a [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md) - i.e., they only have an effect when `<use>` refers to a `<svg>` or `<symbol>` element.

> [!NOTE]
> Starting with SVG2, `x`, `y`, `width`, and `height` are _Geometry Properties_, meaning those attributes can also be used as CSS properties for that element.

## DOM Interface

This element implements the [SVGUseElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGUseElement) interface.

## Example

The following example shows how to use the `<use>` element to draw multiple circles with different fill and stroke colors.

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 30 10" xmlns="http://www.w3.org/2000/svg">
  <circle id="myCircle" cx="5" cy="5" r="4" />
  <use href="#myCircle" x="10" fill="blue" />
  <use href="#myCircle" x="20" fill="white" stroke="red" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/use)

## Usage notes

Most attributes on `<use>` are ignored if the corresponding attribute is already defined on the element _referenced_ by `<use>`. (This differs from how CSS style attributes override those set 'earlier' in the cascade).
**Only** the attributes [x](Web-SVG-Reference-Attribute-x--a348685381.md), [y](Web-SVG-Reference-Attribute-y--3af3269b37.md), [width](Web-SVG-Reference-Attribute-width--839b83089b.md), [height](Web-SVG-Reference-Attribute-height--6ea23a439b.md) and [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) on the `<use>` element will or may have some effect, described later, if the referenced element has already defined the corresponding attribute. However, _any other attributes_ not set on the referenced element **will** be applied to the `<use>` element.

Since the cloned nodes are not exposed, care must be taken when using [CSS](../web-css/Web-CSS--2f6ea8623d.md) to style a `<use>` element and its cloned descendants. CSS properties are not guaranteed to be inherited by the cloned DOM unless you explicitly request them using [CSS inheritance](../web-css/Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md).

For security reasons, browsers may apply the [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) on `<use>` elements and may refuse to load a cross-origin URL in the [href](Web-SVG-Reference-Attribute-href--2c62bf6c53.md) attribute. There is currently no defined way to set a cross-origin policy for `<use>` elements.

### Loading resources from external files via `<use>`

You can load nodes from an external SVG file via the `<use>` element by specifying the path of the file followed by a URL fragment pointing to the `id` of the node to load:

```html
<svg>
  <use href="../assets/my-svg.svg#my-fragment"></use>
</svg>
```

Historically, the URL fragment was always required, even if you just wanted to load the entire SVG document. In such a case, the `id` would be included on the SVG root element:

```html
<svg xmlns="http://www.w3.org/2000/svg" id="my-fragment">
  <circle cx="150" cy="100" r="80" fill="green" />
</svg>
```

However, modern implementations have been updated so that if you want to load the entire external document, you can refer to it without a URL fragment (and the `id` is no longer needed on the SVG document root element):

```html
<svg>
  <use href="../assets/my-svg.svg"></use>
</svg>
```

Check the [Browser compatibility](#browser_compatibility) table for browser support.

### Loading resources from data URIs via `<use>`

Loading resources with data URIs in the `href` attribute is deprecated for security reasons. This applies to `<use href="data:..."` and also when setting `href` by using the [`set`](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set) or [`setAttribute`](../web-api/Web-API-Element-setAttribute--94bc409c95.md) method.

Again, check the [Browser compatibility](#browser_compatibility) table for browser support.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/use)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/use)
