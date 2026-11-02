---
title: MDN — SVGFEGaussianBlurElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 79342b5593a9d7127c7f2f3e0f04333339242716184e4e05f43e6fc1c777830c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — SVGFEGaussianBlurElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [SVGFEGaussianBlurElement: edgeMode property](Web-API-SVGFEGaussianBlurElement-edgeMode--02269fb06f.md) · [SVGFEGaussianBlurElement: result property](Web-API-SVGFEGaussianBlurElement-result--e612e3d3ce.md) · [SVGFEGaussianBlurElement: x property](Web-API-SVGFEGaussianBlurElement-x--29afaba9a3.md) · [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) · [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGFEGaussianBlurElement`

## Reference text

The **`SVGFEGaussianBlurElement`** interface corresponds to the [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement)

## Instance properties

_This interface also inherits properties from its parent interface, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFEGaussianBlurElement.edgeMode](Web-API-SVGFEGaussianBlurElement-edgeMode--02269fb06f.md) *[read-only]*
  - : An [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration) that determines what color values to use when the blur needs to sample pixels beyond the edge of the input image. It reflects the [edgeMode](../web-svg/Web-SVG-Reference-Attribute-edgeMode--e97f7f0ff0.md) attribute of the given [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) element.
- [SVGFEGaussianBlurElement.height](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/height) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [height](../web-svg/Web-SVG-Reference-Attribute-height--6ea23a439b.md) attribute of the given element.
- [SVGFEGaussianBlurElement.in1](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/in1) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [in](../web-svg/Web-SVG-Reference-Attribute-in--ab60e032e2.md) attribute of the given element.
- [SVGFEGaussianBlurElement.result](Web-API-SVGFEGaussianBlurElement-result--e612e3d3ce.md) *[read-only]*
  - : An [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString) corresponding to the [result](../web-svg/Web-SVG-Reference-Attribute-result--3fb2e6be66.md) attribute of the given element.
- [SVGFEGaussianBlurElement.stdDeviationX](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/stdDeviationX) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the (possibly automatically computed) X component of the [stdDeviation](../web-svg/Web-SVG-Reference-Attribute-stdDeviation--6f51b9a134.md) attribute of the given element.
- [SVGFEGaussianBlurElement.stdDeviationY](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/stdDeviationY) *[read-only]*
  - : An [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber) corresponding to the (possibly automatically computed) Y component of the [stdDeviation](../web-svg/Web-SVG-Reference-Attribute-stdDeviation--6f51b9a134.md) attribute of the given element.
- [SVGFEGaussianBlurElement.width](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/width) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [width](../web-svg/Web-SVG-Reference-Attribute-width--839b83089b.md) attribute of the given element.
- [SVGFEGaussianBlurElement.x](Web-API-SVGFEGaussianBlurElement-x--29afaba9a3.md) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the given element.
- [SVGFEGaussianBlurElement.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/y) *[read-only]*
  - : An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength) corresponding to the [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) attribute of the given element.

## Instance methods

_This interface also inherits methods of its parent, [SVGElement](Web-API-SVGElement--3f498e5b8b.md)._

- [SVGFEGaussianBlurElement.setStdDeviation()](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/setStdDeviation)
  - : Sets the values for the `stdDeviation` attribute.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement)

## See also

- [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md)
