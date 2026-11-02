---
title: 'MDN — SVGFEImageElement: x property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/x
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 637a7e41fa81352b87a03f3b0fa5003c8e3dbaca3eddce739eb4cf9f970c038b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — SVGFEImageElement: x property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEImageElement: y property](Web-API-SVGFEImageElement-y--90216d9cbb.md) · [`mix-blend-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) · [`<blend-mode>` CSS type](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) · [SVG Attribute reference](../web-svg/Web-SVG-Reference-Attribute--f1085f013b.md) · [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/x) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeimageelement/x/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeimageelement/x/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEImageElement.x`

## Reference text

The **`x`** read-only property of the [SVGFEImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement) interface describes the horizontal coordinate of the position of an SVG filter primitive as a [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

It reflects the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage) element, which fetches image data from an external source and provides the pixel data as output. The attribute is a [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md). The `<coordinate>` is a length in the user coordinate system that is the given distance from the origin of the user coordinate system along the x-axis. If the `x` attribute is a percent value, the property value is relative to the width of the filter region in user coordinate system units. The default value is `0`.

## Value

An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

## Example

```js
const feImage = document.querySelector("feImage");
const leftPosition = feImage.x;
console.log(leftPosition.baseVal.value); // the `x` value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/x)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/x)

## See also

- [SVGFEImageElement.y](Web-API-SVGFEImageElement-y--90216d9cbb.md)
- [SVG tutorial: Filter effects](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Filter_effects--8576db6e27.md)
- [SVG Filter primitive attributes](../web-svg/Web-SVG-Reference-Attribute--f1085f013b.md)
- CSS [blend-mode](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- CSS [mix-blend-mode](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) property
