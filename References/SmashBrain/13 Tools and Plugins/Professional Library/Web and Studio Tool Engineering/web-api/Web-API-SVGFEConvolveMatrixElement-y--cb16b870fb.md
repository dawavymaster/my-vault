---
title: 'MDN — SVGFEConvolveMatrixElement: y property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/y
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc6c28c08be08af99162a2d371cc37c78a89b8f83ecf70fa3c792a18998e7685
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — SVGFEConvolveMatrixElement: y property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEConvolveMatrixElement](Web-API-SVGFEConvolveMatrixElement--95d510d79e.md) · [SVGFEConvolveMatrixElement: x property](Web-API-SVGFEConvolveMatrixElement-x--661f1ff0fe.md) · [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) · [SVG: Scalable Vector Graphics](../web-svg/Web-SVG--08f1599d21.md) · [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/y) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/y/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/y/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEConvolveMatrixElement.y`

## Reference text

The **`y`** read-only property of the [SVGFEConvolveMatrixElement](Web-API-SVGFEConvolveMatrixElement--95d510d79e.md) interface describes the vertical coordinate of the position of an SVG filter primitive as a [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

It reflects the [feConvolveMatrix](../web-svg/Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md) element's [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) filter primitive attribute value. The `<feConvolveMatrix>` filter applies a matrix convolution effect, combining pixels in the input image with neighboring pixels to produce a convolution effect such as blurring, edge detection, sharpening, embossing or beveling.

The attribute is a [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md). The `<coordinate>` is a length in the user coordinate system that is the given distance from the origin of the filter along the y-axis. If the `y` attribute is a percent value, the property value is a relative to the height of the filter region in user coordinate system units. The default value is `0`.

## Value

An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

## Example

```js
const feConvolveMatrix = document.querySelector("feConvolveMatrix");
const topPosition = feConvolveMatrix.y;
console.log(topPosition.baseVal.value); // the `y` value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/y)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/y)

## See also

- [SVGFEConvolveMatrixElement.x](Web-API-SVGFEConvolveMatrixElement-x--661f1ff0fe.md)
- [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) module
- SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, SVG [filter](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute in [SVG](../web-svg/Web-SVG--08f1599d21.md)
- [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md)
