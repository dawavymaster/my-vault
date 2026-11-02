---
title: 'MDN — SVGFEColorMatrixElement: y property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/y
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50505234783180c060390a00341536bd872d619f9082c37ff954e0965a593815
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — SVGFEColorMatrixElement: y property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Alpha (alpha channel)](../glossary/Glossary-Alpha--44c42a1f35.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [SVGFEColorMatrixElement](Web-API-SVGFEColorMatrixElement--b3a7fe5f6c.md) · [SVGFEColorMatrixElement: x property](Web-API-SVGFEColorMatrixElement-x--02a52edfd4.md) · [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md) · [`mix-blend-mode` CSS property](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/y) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecolormatrixelement/y/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgfecolormatrixelement/y/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.SVGFEColorMatrixElement.y`

## Reference text

The **`y`** read-only property of the [SVGFEColorMatrixElement](Web-API-SVGFEColorMatrixElement--b3a7fe5f6c.md) interface describes the vertical coordinate of the position of an SVG filter primitive as a [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

It reflects the [feColorMatrix](../web-svg/Web-SVG-Reference-Element-feColorMatrix--390ec51ce1.md) element's [y](../web-svg/Web-SVG-Reference-Attribute-y--3af3269b37.md) filter primitive attribute value. The `<feColorMatrix>` filter applies a matrix transformation on the [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) color and [alpha](../glossary/Glossary-Alpha--44c42a1f35.md) values. The attribute is a [`<length>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md) or [`<percentage>`](../web-svg/Web-SVG-Guides-Content_type--09af16a30a.md). The `<coordinate>` is a length in the user coordinate system that is the given distance from the origin of the filter along the y-axis. If the `y` attribute is a percent value, the property value is a relative to the height of the filter region in user coordinate system units. The default value is `0`.

## Value

An [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength).

## Example

```js
const feColorMatrix = document.querySelector("feColorMatrix");
const topPosition = feColorMatrix.y;
console.log(topPosition.baseVal.value); // the `y` value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/y)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEColorMatrixElement/y)

## See also

- [SVGFEColorMatrixElement.x](Web-API-SVGFEColorMatrixElement-x--02a52edfd4.md)
- CSS [blend-mode](../web-css/Web-CSS-Reference-Values-blend-mode--9efaac4242.md) data type
- CSS [mix-blend-mode](../web-css/Web-CSS-Reference-Properties-mix-blend-mode--6fb97191ca.md) property
- [CSS filter effects](../web-css/Web-CSS-Guides-Filter_effects--8f67c27474.md)
- SVG [filter](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/filter) element, SVG [filter](../web-svg/Web-SVG-Reference-Attribute-filter--60f9c522d5.md) attribute in [SVG](../web-svg/Web-SVG--08f1599d21.md)
- [Applying SVG effects to HTML content](../web-svg/Web-SVG-Guides-Applying_SVG_effects_to_HTML_content--6ad0a28377.md)
