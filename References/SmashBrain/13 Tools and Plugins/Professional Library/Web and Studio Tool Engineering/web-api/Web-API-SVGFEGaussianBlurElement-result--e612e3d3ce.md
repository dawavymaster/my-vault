---
title: 'MDN — SVGFEGaussianBlurElement: result property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/result
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09dbfa515d3832d0b2bcea26513b08b7f1ab3dbee730b8fc37427e7453832ceb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — SVGFEGaussianBlurElement: result property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md) · [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`mix-blend-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) · [`<blend-mode>` CSS type](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) · [`<custom-ident>` CSS type](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) · [`blur()` CSS function](../web-css/Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/result) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/result/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/result/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEGaussianBlurElement.result`

## Reference text

The **`result`** read-only property of the [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md) interface describes the assigned name of an SVG filter primitive as a [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString).

It reflects the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) element, which blurs an input image. The attribute value is a [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md). If supplied, then graphics that result from processing this filter primitive can be referenced by an [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute on a subsequent filter primitive within the same [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element.

If no `result` attribute is defined, the filter's `result.baseVal` and `result.animVal` are empty strings, and the output of the `<feGaussianBlur>` filter will only be available for re-use as the implicit input into the next filter primitive if that filter primitive provides no value for its `in` attribute.

## Value

An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString).

## Example

```js
const feGaussianBlurElement = document.querySelector("feGaussianBlur");
const filterName = feGaussianBlurElement.result;
console.log(filterName.baseVal); // the filter's assigned name
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/result)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/result)

## See also

- [SVGFEGaussianBlurElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/in1)
- [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) data type
- [SVG filter tutorial](../web-svg/Web-SVG-Guides-SVG_filters--988d32f6bc.md)
- CSS [blend-mode](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- CSS [blur()](../web-css/Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md) function
- [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) module- CSS [mix-blend-mode](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) property
