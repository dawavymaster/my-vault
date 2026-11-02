---
title: 'MDN — SVGFEImageElement: result property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/result
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e375be15a4a4258ceb7b51fec2b737f3a388fdd06759336e124f55181f96fef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — SVGFEImageElement: result property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`mix-blend-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) · [`<blend-mode>` CSS type](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) · [`<custom-ident>` CSS type](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) · [SVG Attribute reference](../web-svg/Web-SVG-Reference-Attribute--f1085f013b.md) · [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) · [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/result) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeimageelement/result/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfeimageelement/result/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEImageElement.result`

## Reference text

The **`result`** read-only property of the [SVGFEImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement) interface describes the assigned name of an SVG filter primitive as a [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString).

It reflects the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage) element, which fetches image data from an external source and provides the pixel data as output. The attribute value is a [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md). If supplied, then graphics that result from processing this filter primitive can be referenced by an [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute on a subsequent filter primitive within the same [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element.

If no `result` attribute is defined, the filter's `result.baseVal` and `result.animVal` are empty strings, and the output of the `<feImage>` filter will only be available for re-use as the implicit input into the next filter primitive if that filter primitive provides no value for its `in` attribute.

## Value

An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString).

## Example

```js
const feImageElement = document.querySelector("feImage");
const filterName = feImageElement.result;
console.log(filterName.baseVa); // the filter's assigned name
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/result)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement/result)

## See also

- [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) data type
- [SVG tutorial: Filter effects](../web-svg/Web-SVG-Tutorials-SVG_from_scratch-Filter_effects--8576db6e27.md)
- [SVG Filter primitive attributes](../web-svg/Web-SVG-Reference-Attribute--f1085f013b.md)
- CSS [blend-mode](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- CSS [mix-blend-mode](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) property
