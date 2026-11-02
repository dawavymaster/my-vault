---
title: MDN — <clipPath>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/clipPath
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c64f1ceb521e5ac65206a509e69cf74b79d52798b0129c3fe400f5c2ecf9a553
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — <clipPath>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Introduction to CSS clipping](../web-css/Web-CSS-Guides-Masking-Clipping--121feb673d.md) · [`clip-path` CSS property](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) · [`pointer-events` CSS property](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [clip-path](Web-SVG-Reference-Attribute-clip-path--513ef0fb7a.md) · [clipPathUnits](Web-SVG-Reference-Attribute-clipPathUnits--1613a3398f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/clipPath) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/clippath/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/clippath/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.clipPath`

## Reference text

The **`<clipPath>`** [SVG](Web-SVG--08f1599d21.md) element defines a clipping path, to be used by the [clip-path](Web-SVG-Reference-Attribute-clip-path--513ef0fb7a.md) property.

A clipping path restricts the region to which paint can be applied. Conceptually, parts of the drawing that lie outside of the region bounded by the clipping path are not drawn.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/clipPath)

## Attributes

- [clipPathUnits](Web-SVG-Reference-Attribute-clipPathUnits--1613a3398f.md)
  - : Defines the coordinate system for the contents of the `<clipPath>` element.
    _Value type_: `userSpaceOnUse` | `objectBoundingBox`; _Default value_: `userSpaceOnUse`; _Animatable_: **yes**

## DOM Interface

This element implements the [SVGClipPathElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100">
  <clipPath id="myClip">
    <!--
      Everything outside the circle will be
      clipped and therefore invisible.
    -->
    <circle cx="40" cy="35" r="35" />
  </clipPath>

  <!-- The original black heart, for reference -->
  <path
    id="heart"
    d="M10,30 A20,20,0,0,1,50,30 A20,20,0,0,1,90,30 Q90,60,50,90 Q10,60,10,30 Z" />

  <!--
    Only the portion of the red heart
    inside the clip circle is visible.
  -->
  <use clip-path="url(#myClip)" href="#heart" fill="red" />
</svg>
```

```css
/* With a touch of CSS for browsers who *
 * implemented the r Geometry Property. */

@keyframes openYourHeart {
  from {
    r: 0;
  }
  to {
    r: 60px;
  }
}

#myClip circle {
  animation: openYourHeart 15s infinite;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/clipPath)

A clipping path is conceptually equivalent to a custom viewport for the referencing element. Thus, it affects the _rendering_ of an element, but not the element's _inherent geometry_. The bounding box of a clipped element (meaning, an element which references a `<clipPath>` element via a [clip-path](Web-SVG-Reference-Attribute-clip-path--513ef0fb7a.md) property, or a child of the referencing element) must remain the same as if it were not clipped.

By default, [pointer-events](../web-css/Web-CSS-Reference-Properties-pointer-events--a42d73b84f.md) are not dispatched on clipped regions. For example, a circle with a radius of `10` which is clipped to a circle with a radius of `5` will not receive "click" events outside the smaller radius.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/clipPath)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/clipPath)

## See also

- [mask](Web-SVG-Reference-Element-mask--c937f72503.md)
- CSS [clip-path](../web-css/Web-CSS-Reference-Properties-clip-path--9a10446fa0.md) property
- [Introduction to CSS clipping](../web-css/Web-CSS-Guides-Masking-Clipping--121feb673d.md)
- [CSS masking](../web-css/Web-CSS-Guides-Masking-Clipping--121feb673d.md) module
