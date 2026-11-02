---
title: MDN — <view>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/view
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c60c6c701252ba4e4c8b4d777f51f66ae0dea9fac5da9bb0c41c1553beebeaa6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — <view>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`id` HTML global attribute](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md) · [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/view) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/view/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/view/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.view`

## Reference text

The **`<view>`** [SVG](Web-SVG--08f1599d21.md) element defines a particular view of an SVG document. A specific view can be displayed by referencing the `<view>` element's [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) as the target fragment of a URL.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/view)

## Attributes

- [preserveAspectRatio](Web-SVG-Reference-Attribute-preserveAspectRatio--ca42327817.md)
  - : This attribute defines how the SVG fragment must be deformed if it is embedded in a container with a different [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).
    _Value type_: (`none` | `xMinYMin` | `xMidYMin` | `xMaxYMin` | `xMinYMid` | `xMidYMid` | `xMaxYMid` | `xMinYMax` | `xMidYMax` | `xMaxYMax`) (`meet` | `slice`)?; _Default value_: `xMidYMid meet`; _Animatable_: **yes**
- [viewBox](Web-SVG-Reference-Attribute-viewBox--287a30fbd3.md)
  - : This attribute defines the bound of the SVG viewport for the pattern fragment.
    _Value type_: **[\<list-of-numbers>](Web-SVG-Guides-Content_type--09af16a30a.md)**; _Default value_: none; _Animatable_: **yes**
- [zoomAndPan](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/zoomAndPan) *[deprecated]*
  - : This attribute specifies whether the SVG document can be magnified and panned.
    _Value type_: **disable | magnify**; _Default value_: magnify; _Animatable_: **no**

## DOM Interface

This element implements the [SVGViewElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGViewElement) interface.

## Example

### SVG

```svg
<svg viewBox="0 0 300 100" width="300" height="100"
      xmlns="http://www.w3.org/2000/svg">

  <view id="one" viewBox="0 0 100 100" />
  <circle cx="50" cy="50" r="40" fill="red" />

  <view id="two" viewBox="100 0 100 100" />
  <circle cx="150" cy="50" r="40" fill="green" />

  <view id="three" viewBox="200 0 100 100" />
  <circle cx="250" cy="50" r="40" fill="blue" />
</svg>
```

### HTML

```html
<img src="example.svg" alt="three circles" width="300" height="100" />
<br />
<img src="example.svg#three" alt="blue circle" width="100" height="100" />
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/view)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/view)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/view)
