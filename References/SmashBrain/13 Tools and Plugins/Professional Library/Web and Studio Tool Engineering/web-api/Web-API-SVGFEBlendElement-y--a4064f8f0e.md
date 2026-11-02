---
title: 'MDN — SVGFEBlendElement: y property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/y
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da8da417544e4c44a7445ffb789615cd30d142bd8a0ea021aca7d7b272484bb9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — SVGFEBlendElement: y property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEBlendElement](Web-API-SVGFEBlendElement--31ef893337.md) · [`mix-blend-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) · [`<blend-mode>` CSS type](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) · [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/y) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeblendelement/y/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeblendelement/y/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEBlendElement.y`

## Reference text

The **`y`** read-only property of the [SVGFEBlendElement](Web-API-SVGFEBlendElement--31ef893337.md) interface describes the vertical coordinate of the position of an SVG filter primitive as a [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

It reflects the [feBlend](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feBlend) element's [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) filter primitive attribute value.
The `<feBlend>` SVG filter blends two input images together using commonly used imaging software [blending modes](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md).

The attribute is a [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md). The `<coordinate>` is a length in the user coordinate system that is the given distance from the origin of the user coordinate system along the y-axis. If the `y` attribute is a percent value, the property value is a relative to the height of the filter region in user coordinate system units. The default value is `0`.

## Value

An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

## Example

```js
const feBlend = document.querySelector("feBlend");
const topPosition = feBlend.y;
console.log(topPosition.baseVal.value); // the `y` value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/y)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/y)

## See also

- [SVGFEBlendElement.x](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEBlendElement/x)
- CSS [blend-mode](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- CSS [mix-blend-mode](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) property
