---
title: 'MDN — SVGFEColorMatrixElement: x property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/x
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c08c19b983a11ddb1c5c8faf825e94b6f592a1d1f0b103d30b3334615bcb8c31
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — SVGFEColorMatrixElement: x property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Alpha (alpha channel)](../glossary/Glossary-Alpha--44c42a1f35.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [SVGFEColorMatrixElement](Web-API-SVGFEColorMatrixElement--b3a7fe5f6c.md) · [SVGFEColorMatrixElement: y property](Web-API-SVGFEColorMatrixElement-y--a0c92ad2fb.md) · [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`mix-blend-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/x) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecolormatrixelement/x/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecolormatrixelement/x/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEColorMatrixElement.x`

## Reference text

The **`x`** read-only property of the [SVGFEColorMatrixElement](Web-API-SVGFEColorMatrixElement--b3a7fe5f6c.md) interface describes the horizontal coordinate of the position of an SVG filter primitive as a [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

It reflects the [feColorMatrix](../web-svg/Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) element's [x](../web-svg/Web-SVG-Reference-Attribute-x--a348685381.md) filter primitive attribute value. The `<feColorMatrix>` filter applies a matrix transformation on the [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) color and [alpha](../glossary/Glossary-Alpha--44c42a1f35.md) values. The attribute is a [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md). The `<coordinate>` is a length in the user coordinate system that is the given distance from the origin of the user coordinate system along the x-axis. If the `x` attribute is a percent value, the property value is relative to the width of the filter region in user coordinate system units. The default value is `0`.

## Value

An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

## Example

```js
const feColorMatrix = document.querySelector("feColorMatrix");
const leftPosition = feColorMatrix.x;
console.log(leftPosition.baseVal.value); // the `x` value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/x)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/x)

## See also

- [SVGFEColorMatrixElement.y](Web-API-SVGFEColorMatrixElement-y--a0c92ad2fb.md)
- CSS [blend-mode](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- CSS [mix-blend-mode](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) property
- [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md)
- SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, SVG [filter](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute in [SVG](../web-svg/Web-SVG--08f1599d21.md)
- [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md)
