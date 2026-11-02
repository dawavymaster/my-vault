---
title: 'MDN — SVGFEConvolveMatrixElement: x property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/x
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 925f4b5443923676e0e0bd103c6de7595ae0572cb340534c540f2c69a903d4c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — SVGFEConvolveMatrixElement: x property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEConvolveMatrixElement](Web-API-SVGFEConvolveMatrixElement--95d510d79e.md) · [SVGFEConvolveMatrixElement: y property](Web-API-SVGFEConvolveMatrixElement-y--cb16b870fb.md) · [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) · [SVG: Scalable Vector Graphics](../web-svg/Web-SVG--08f1599d21.md) · [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/x) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/x/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/x/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEConvolveMatrixElement.x`

## Reference text

The **`x`** read-only property of the [SVGFEConvolveMatrixElement](Web-API-SVGFEConvolveMatrixElement--95d510d79e.md) interface describes the horizontal coordinate of the position of an SVG filter primitive as a [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

It reflects the [feConvolveMatrix](../web-svg/Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md) element's [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) filter primitive attribute value. The `<feConvolveMatrix>` filter applies a matrix convolution effect, combining pixels in the input image with neighboring pixels to produce a convolution effect such as blurring, edge detection, sharpening, embossing or beveling. The attribute is a [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md). The `<coordinate>` is a length in the user coordinate system that is the given distance from the origin of the user coordinate system along the x-axis. If the `x` attribute is a percent value, the property value is relative to the width of the filter region in user coordinate system units. The default value is `0`.

## Value

An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

## Example

```js
const feConvolveMatrix = document.querySelector("feConvolveMatrix");
const leftPosition = feConvolveMatrix.x;
console.log(leftPosition.baseVal.value); // the `x` value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/x)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/x)

## See also

- [SVGFEConvolveMatrixElement.y](Web-API-SVGFEConvolveMatrixElement-y--cb16b870fb.md)
- [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) module
- SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, SVG [filter](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute in [SVG](../web-svg/Web-SVG--08f1599d21.md)
- [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md)
