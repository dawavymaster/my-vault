---
title: 'MDN — SVGAnimatedLengthList: baseVal property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList/baseVal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b277ee5847c50ba043eeafaf0c1a62a92211f7e7dde34a3a21cdc05327fb2626
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — SVGAnimatedLengthList: baseVal property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) · [<text>](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) · [<tspan>](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList/baseVal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimatedlengthlist/baseval/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svganimatedlengthlist/baseval/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGAnimatedLengthList.baseVal`

## Reference text

The **`baseVal`** read-only property of the [SVGAnimatedLengthList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList) interface represents the base (non-animated) value of an animatable attribute that accepts a list of [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md), [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md), or [`<number>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) values.

Some SVG attributes, like the `x`, `y`, `dx`, and `dy` attributes of the [`<tspan>`](../web-svg/Web-SVG-Reference-Element-tspan--798788b2ac.md) and [`<text>`](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) elements, accept a list of length, percentages, or numbers as a value. This property reflects the attribute value, in its non-animated state, as a live [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md) object.

## Value

An [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md) object representing the base value of the attribute.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList/baseVal)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList/baseVal)

## See also

- [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md)
- [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md)
- [`<number>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md)
- [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md)
