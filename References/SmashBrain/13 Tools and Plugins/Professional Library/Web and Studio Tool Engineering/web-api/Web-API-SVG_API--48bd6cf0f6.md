---
title: MDN — SVG API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVG_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f298bca44fb74592d7513fb66f2291e5c6f4aaa86ca380722359cf189dd21d71
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — SVG API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGAElement](Web-API-SVGAElement--9570012226.md) · [SVGAngle](Web-API-SVGAngle--ab90b157ba.md) · [SVGAnimationElement](Web-API-SVGAnimationElement--167c4c221b.md) · [SVGComponentTransferFunctionElement](Web-API-SVGComponentTransferFunctionElement--2e3e365b53.md) · [SVGElement](Web-API-SVGElement--3f498e5b8b.md) · [SVGFEBlendElement](Web-API-SVGFEBlendElement--31ef893337.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVG_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svg_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svg_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://w3c.github.io/svgwg/svg2-draft/`

## Reference text

[MDN DefaultAPISidebar — SVG](https://developer.mozilla.org/en-US/docs/Web/API/SVG_API)

SVG provides elements for circles, rectangles, and simple and complex curves. The elements' attribute values specify how these must be drawn. The **SVG API** is the subset of the **DOM** connecting these SVG elements and their attribute values to scripts or programming languages by representing them in memory. The SVG API thus provides methods that allow programmatic access to the SVG elements and their attribute values.

The SVG API is a set of interfaces that have been categorized into the following broad categories:

1. [The element interfaces](#svg_element_interfaces) provide access to the properties of SVG elements and methods to manipulate them.
2. [The static data type](#svg_data_type_interfaces) interfaces provide access to element attribute values and methods to manipulate them.
3. For attributes that can be animated, the [animated data type interfaces](#svg_data_type_interfaces) provide read-only access to the current animated value of an attribute.
4. [The Synchronized Multimedia Integration Language (SMIL) interfaces](#smil-related_interfaces)
5. [Others](#other_svg_interfaces)

## Interfaces

### SVG element interfaces

- [SVGAElement](Web-API-SVGAElement--9570012226.md)
- [SVGAnimationElement](Web-API-SVGAnimationElement--167c4c221b.md)
- [SVGAnimateElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateElement)
- [SVGAnimateMotionElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateMotionElement)
- [SVGAnimateTransformElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateTransformElement)
- [SVGCircleElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGCircleElement)
- [SVGClipPathElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGClipPathElement)
- [SVGComponentTransferFunctionElement](Web-API-SVGComponentTransferFunctionElement--2e3e365b53.md)
- [SVGDefsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGDefsElement)
- [SVGDescElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGDescElement)
- [SVGDiscardElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGDiscardElement)
- [SVGElement](Web-API-SVGElement--3f498e5b8b.md)
- [SVGEllipseElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGEllipseElement)
- [SVGFEBlendElement](Web-API-SVGFEBlendElement--31ef893337.md)
- [SVGFEColorMatrixElement](Web-API-SVGFEColorMatrixElement--b3a7fe5f6c.md)
- [SVGFEComponentTransferElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEComponentTransferElement)
- [SVGFECompositeElement](Web-API-SVGFECompositeElement--ae7223b2c4.md)
- [SVGFEConvolveMatrixElement](Web-API-SVGFEConvolveMatrixElement--95d510d79e.md)
- [SVGFEDiffuseLightingElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDiffuseLightingElement)
- [SVGFEDisplacementMapElement](Web-API-SVGFEDisplacementMapElement--39fd10283a.md)
- [SVGFEDistantLightElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDistantLightElement)
- [SVGFEDropShadowElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEDropShadowElement)
- [SVGFEFloodElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFloodElement)
- [SVGFEFuncAElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncAElement)
- [SVGFEFuncBElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncBElement)
- [SVGFEFuncGElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncGElement)
- [SVGFEFuncRElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEFuncRElement)
- [SVGFEGaussianBlurElement](Web-API-SVGFEGaussianBlurElement--f3c3902441.md)
- [SVGFEImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEImageElement)
- [SVGFEMergeElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMergeElement)
- [SVGFEMergeNodeElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEMergeNodeElement)
- [SVGFEMorphologyElement](Web-API-SVGFEMorphologyElement--8d138eb7b5.md)
- [SVGFEOffsetElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEOffsetElement)
- [SVGFEPointLightElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFEPointLightElement)
- [SVGFESpecularLightingElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFESpecularLightingElement)
- [SVGFESpotLightElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFESpotLightElement)
- [SVGFETileElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFETileElement)
- [SVGFETurbulenceElement](Web-API-SVGFETurbulenceElement--d0563a2160.md)
- [SVGFilterElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGFilterElement)
- [SVGForeignObjectElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGForeignObjectElement)
- [SVGGElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGElement)
- [SVGGeometryElement](Web-API-SVGGeometryElement--7ff2cbda5b.md)
- [SVGGradientElement](Web-API-SVGGradientElement--2f23b45082.md)
- [SVGGraphicsElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGGraphicsElement)
- [SVGImageElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGImageElement)
- [SVGLinearGradientElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGLinearGradientElement)
- [SVGLineElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGLineElement)
- [SVGMarkerElement](Web-API-SVGMarkerElement--9ad5693f2c.md) *[experimental]*
- [SVGMaskElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGMaskElement)
- [SVGMetadataElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGMetadataElement)
- [SVGMPathElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGMPathElement)
- [SVGPathElement](Web-API-SVGPathElement--a81470263c.md)
- [SVGPatternElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGPatternElement)
- [SVGPolylineElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGPolylineElement)
- [SVGPolygonElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGPolygonElement)
- [SVGRadialGradientElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGRadialGradientElement)
- [SVGRectElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGRectElement)
- [SVGScriptElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGScriptElement)
- [SVGSetElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGSetElement)
- [SVGStopElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGStopElement)
- [SVGStyleElement](Web-API-SVGStyleElement--b82728e613.md)
- [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md)
- [SVGSwitchElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGSwitchElement)
- [SVGSymbolElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGSymbolElement)
- [SVGTextContentElement](Web-API-SVGTextContentElement--165ff3b6ae.md)
- [SVGTextElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextElement)
- [SVGTextPathElement](Web-API-SVGTextPathElement--e6dd1724f3.md)
- [SVGTextPositioningElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTextPositioningElement)
- [SVGTitleElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTitleElement)
- [SVGTSpanElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGTSpanElement)
- [SVGUseElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGUseElement)
- [SVGViewElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGViewElement)

### SVG data type interfaces

Here are the DOM APIs for data types used in the definitions of SVG properties and attributes.

#### Static type

- [SVGAngle](Web-API-SVGAngle--ab90b157ba.md)
- [SVGLength](Web-API-SVGLength--2a10c9d440.md)
- [SVGLengthList](Web-API-SVGLengthList--c6ba64219c.md)
- [SVGNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGNumber)
- [SVGNumberList](Web-API-SVGNumberList--df5ee9f8fc.md)
- [SVGPreserveAspectRatio](Web-API-SVGPreserveAspectRatio--84b4ef6728.md)
- [SVGStringList](Web-API-SVGStringList--14c1dc6e28.md)
- [SVGTransform](Web-API-SVGTransform--7494702328.md)
- [SVGTransformList](Web-API-SVGTransformList--b4a784b5e6.md)

#### Animated type

- [SVGAnimatedAngle](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedAngle)
- [SVGAnimatedBoolean](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedBoolean)
- [SVGAnimatedEnumeration](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedEnumeration)
- [SVGAnimatedInteger](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedInteger)
- [SVGAnimatedLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLength)
- [SVGAnimatedLengthList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedLengthList)
- [SVGAnimatedNumber](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumber)
- [SVGAnimatedNumberList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedNumberList)
- [SVGAnimatedPreserveAspectRatio](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedPreserveAspectRatio)
- [SVGAnimatedRect](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedRect)
- [SVGAnimatedString](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedString)
- [SVGAnimatedTransformList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedTransformList)

### SMIL-related interfaces

- [TimeEvent](https://developer.mozilla.org/en-US/docs/Web/API/TimeEvent)

### Other SVG interfaces

- [ShadowAnimation](https://developer.mozilla.org/en-US/docs/Web/API/ShadowAnimation)
- [SVGUnitTypes](https://developer.mozilla.org/en-US/docs/Web/API/SVGUnitTypes)
- [SVGUseElementShadowRoot](https://developer.mozilla.org/en-US/docs/Web/API/SVGUseElementShadowRoot)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVG_API)

## See also

- [Getting Started with SVG](../web-svg/Web-SVG--08f1599d21.md)
