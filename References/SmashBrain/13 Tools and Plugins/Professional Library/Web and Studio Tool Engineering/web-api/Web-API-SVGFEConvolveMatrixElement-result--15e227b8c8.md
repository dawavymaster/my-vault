---
title: 'MDN — SVGFEConvolveMatrixElement: result property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/result
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c256e494b3883b5aea22f6c66b97b25137587b58cf9e11d69f3cc61912515c93
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — SVGFEConvolveMatrixElement: result property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEConvolveMatrixElement](Web-API-SVGFEConvolveMatrixElement--95d510d79e.md) · [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`<custom-ident>` CSS type](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) · [SVG: Scalable Vector Graphics](../web-svg/Web-SVG--08f1599d21.md) · [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md) · [filter](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/result) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/result/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeconvolvematrixelement/result/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEConvolveMatrixElement.result`

## Reference text

The **`result`** read-only property of the [SVGFEConvolveMatrixElement](Web-API-SVGFEConvolveMatrixElement--95d510d79e.md) interface describes the assigned name of an SVG filter primitive as a [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString).

It reflects the [feConvolveMatrix](../web-svg/Web-SVG-Reference-Element-feConvolveMatrix--d7e3ad2428.md) element's [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute. The `<feConvolveMatrix>` filter applies a matrix convolution effect, combining pixels in the input image with neighboring pixels to produce a convolution effect such as blurring, edge detection, sharpening, embossing or beveling.

The attribute value is a [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md). If supplied, then graphics that result from processing this filter primitive can be referenced by an [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute on a subsequent filter primitive within the same [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element.

If no `result` attribute is defined, the filter's `result.baseVal` and `result.animVal` are empty strings, and the output of the `<feConvolveMatrix>` filter will only be available for re-use as the implicit input into the next filter primitive if that filter primitive provides no value for its `in` attribute.

## Value

An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString).

## Example

```js
const feConvolveMatrixElement = document.querySelector("feConvolveMatrix");
const filterName = feConvolveMatrixElement.result;
console.log(filterName.baseVal); // the filter's assigned name
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/result)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/result)

## See also

- [SVGFEConvolveMatrixElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEConvolveMatrixElement/in1)
- [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) data type
- [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) module
- SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, SVG [filter](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute in [SVG](../web-svg/Web-SVG--08f1599d21.md)
- [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md)
