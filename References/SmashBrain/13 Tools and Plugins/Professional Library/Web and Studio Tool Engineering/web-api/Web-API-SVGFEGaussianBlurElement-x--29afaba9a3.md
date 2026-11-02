---
title: 'MDN — SVGFEGaussianBlurElement: x property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/x
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ce4626dbe52e2e9ccf4c437480a84d41ff552667b72cf8f03f995e81bd3795f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — SVGFEGaussianBlurElement: x property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md) · [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`mix-blend-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) · [`<blend-mode>` CSS type](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) · [`blur()` CSS function](../web-css/Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md) · [Content type](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/x) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/x/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfegaussianblurelement/x/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEGaussianBlurElement.x`

## Reference text

The **`x`** read-only property of the [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md) interface describes the horizontal coordinate of the position of an SVG filter primitive as a [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

It reflects the [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) attribute of the [feGaussianBlur](../web-svg/Web-SVG-Reference-Element-feGaussianBlur--6b45b2b23b.md) element, which blurs an input image. The attribute is a [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md). The `<coordinate>` is a length in the user coordinate system that is the given distance from the origin of the user coordinate system along the x-axis. If the `x` attribute is a percent value, the property value is relative to the width of the filter region in user coordinate system units. The default value is `0`.

## Value

An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

## Example

```js
const feGaussianBlur = document.querySelector("feGaussianBlur");
const leftPosition = feGaussianBlur.x;
console.log(leftPosition.baseVal.value); // the `x` value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/x)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/x)

## See also

- [SVGFEGaussianBlurElement.y](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEGaussianBlurElement/y)
- [SVG filter tutorial](../web-svg/Web-SVG-Guides-SVG_filters--988d32f6bc.md)
- CSS [blend-mode](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- CSS [blur()](../web-css/Web-CSS-Reference-Values-filter-function-blur--c98ddae4aa.md) function
- [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) module- CSS [mix-blend-mode](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) property
