---
title: MDN — SVGPathElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 86414d926e11f39c15e403bd3cffb5e921ab011ba7b668a6715d13450e0a5507
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 266
---

# MDN — SVGPathElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVGGeometryElement](Web-API-SVGGeometryElement--7ff2cbda5b.md) · [SVGPathElement: getPathData() method](Web-API-SVGPathElement-getPathData--fc30de29ed.md) · [SVGPathElement: getPointAtLength() method](Web-API-SVGPathElement-getPointAtLength--e7f658c4fe.md) · [SVGPathElement: setPathData() method](Web-API-SVGPathElement-setPathData--af2fc26a70.md) · [pathLength](../web-svg/Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpathelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/svgpathelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.SVGPathElement`

## Reference text

The **`SVGPathElement`** interface corresponds to the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement)

> [!NOTE]
> In SVG 2 the `getPathSegAtLength()` and `createSVGPathSeg*` methods were removed and the `pathLength` property and the `getTotalLength()` and `getPointAtLength()` methods were moved to [SVGGeometryElement](Web-API-SVGGeometryElement--7ff2cbda5b.md).

## Instance properties

_This interface inherits properties from its parent, [SVGGeometryElement](Web-API-SVGGeometryElement--7ff2cbda5b.md)._

- [SVGPathElement.pathLength](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/pathLength) *[read-only]*
  - : This property reflects the [pathLength](../web-svg/Web-SVG-Reference-Attribute-pathLength--8b5ec318f0.md) attribute.

## Instance methods

_This interface also inherits methods from its parent, [SVGGeometryElement](Web-API-SVGGeometryElement--7ff2cbda5b.md)._

- [SVGPathElement.getPathData()](Web-API-SVGPathElement-getPathData--fc30de29ed.md) *[experimental]*
  - : Returns the sequence of path segments that corresponds to the path data, optionally normalizing the values and segment types.
- [SVGPathElement.getPointAtLength()](Web-API-SVGPathElement-getPointAtLength--e7f658c4fe.md)
  - : Returns the point at a given distance along the path.
- [SVGPathElement.getTotalLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getTotalLength)
  - : Returns the user agent's computed value for the total length of the path in user units.
- [SVGPathElement.setPathData()](Web-API-SVGPathElement-setPathData--af2fc26a70.md) *[experimental]*
  - : Sets the sequence of path segments as the new path data.
- [SVGPathElement.getPathSegmentAtLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getPathSegmentAtLength) *[experimental]*
  - : Returns the segment at a given distance along the path.

### Deprecated methods

- [SVGPathElement.getPathSegAtLength()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/getPathSegAtLength) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns an unsigned long representing the index within the [pathSegList](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimatedPathData/pathSegList) utilizing the user agent's distance-along-a-path algorithm.
- [SVGPathElement.createSVGPathSegClosePath()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegClosePath) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegClosePath](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegClosePath) object.
- [SVGPathElement.createSVGPathSegMovetoAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegMovetoAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegMovetoAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegMovetoAbs) object.
- [SVGPathElement.createSVGPathSegMovetoRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegMovetoRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegMovetoRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegMovetoRel) object.
- [SVGPathElement.createSVGPathSegLinetoAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegLinetoAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegLinetoAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegLinetoAbs) object.
- [SVGPathElement.createSVGPathSegLinetoRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegLinetoRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegLinetoRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegLinetoRel) object.
- [SVGPathElement.createSVGPathSegCurvetoCubicAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoCubicAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoCubicAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoCubicAbs) object.
- [SVGPathElement.createSVGPathSegCurvetoCubicRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoCubicRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoCubicRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoCubicRel) object.
- [SVGPathElement.createSVGPathSegCurvetoQuadraticAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoQuadraticAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoQuadraticAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoQuadraticAbs) object.
- [SVGPathElement.createSVGPathSegCurvetoQuadraticRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoQuadraticRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoQuadraticRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoQuadraticRel) object.
- [SVGPathElement.createSVGPathSegArcAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegArcAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegArcAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegArcAbs) object.
- [SVGPathElement.createSVGPathSegArcRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegArcRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegArcRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegArcRel) object.
- [SVGPathElement.createSVGPathSegLinetoHorizontalAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegLinetoHorizontalAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegLinetoHorizontalAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegLinetoHorizontalAbs) object.
- [SVGPathElement.createSVGPathSegLinetoHorizontalRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegLinetoHorizontalRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegLinetoHorizontalRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegLinetoHorizontalRel) object.
- [SVGPathElement.createSVGPathSegLinetoVerticalAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegLinetoVerticalAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegLinetoVerticalAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegLinetoVerticalAbs) object.
- [SVGPathElement.createSVGPathSegLinetoVerticalRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegLinetoVerticalRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegLinetoVerticalRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegLinetoVerticalRel) object.
- [SVGPathElement.createSVGPathSegCurvetoCubicSmoothAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoCubicSmoothAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoCubicSmoothAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoCubicSmoothAbs) object.
- [SVGPathElement.createSVGPathSegCurvetoCubicSmoothRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoCubicSmoothRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoCubicSmoothRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoCubicSmoothRel) object.
- [SVGPathElement.createSVGPathSegCurvetoQuadraticSmoothAbs()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoQuadraticSmoothAbs) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoQuadraticSmoothAbs](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoQuadraticSmoothAbs) object.
- [SVGPathElement.createSVGPathSegCurvetoQuadraticSmoothRel()](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement/createSVGPathSegCurvetoQuadraticSmoothRel) *[deprecated]* [Upstream template: non-standard_inline]
  - : Returns a stand-alone, parentless [SVGPathSegCurvetoQuadraticSmoothRel](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathSegCurvetoQuadraticSmoothRel) object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/SVGPathElement)

## See also

- [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) SVG Element
