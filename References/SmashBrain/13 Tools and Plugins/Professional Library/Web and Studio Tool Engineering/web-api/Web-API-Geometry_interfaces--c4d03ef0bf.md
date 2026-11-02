---
title: MDN — Geometry interfaces
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Geometry_interfaces
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6b3b1c7ca95eb66406ea45898e9a2ec6e90165148febfd490c0b1b4f5dd92bb6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — Geometry interfaces

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSTransformComponent: toMatrix() method](Web-API-CSSTransformComponent-toMatrix--5798f6a330.md) · [CanvasRenderingContext2D: getTransform() method](Web-API-CanvasRenderingContext2D-getTransform--700baaccca.md) · [CanvasRenderingContext2D: setTransform() method](Web-API-CanvasRenderingContext2D-setTransform--c0db6b26a1.md) · [Canvas API](Web-API-Canvas_API--69725bfffc.md) · [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md) · [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Geometry_interfaces) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geometry_interfaces/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/geometry_interfaces/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.DOMMatrix', 'api.DOMMatrixReadOnly', 'api.DOMPoint', 'api.DOMPointReadOnly', 'api.DOMQuad', 'api.DOMRect', 'api.DOMRectReadOnly']`

## Reference text

[MDN DefaultAPISidebar — Geometry Interfaces](https://developer.mozilla.org/en-US/docs/Web/API/Geometry_interfaces)

**Geometry interfaces** is a CSS module that provides interfaces for working with 3D and 2D graphics — in particular, for working with points, rectangles, quadrilaterals and [transformation matrices](Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md) (for operations that translate/move, scale, rotate, skew/shear/slant, and flip graphics, as well as for multiplying/chaining and inverting/undoing those operations).

As a web developer, you don't always use the geometry interfaces directly, but instead use other features that rely on them behind the scenes: parts of [CSS Transforms](../web-css/Web-CSS-Guides-Transforms--03ddaefe3c.md), the [Canvas API](Web-API-Canvas_API--69725bfffc.md), the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md), and (more directly) [VideoFrame.visibleRect](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/visibleRect), [Element.getClientRects()](Web-API-Element-getClientRects--359330b661.md), and [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md).

> [!NOTE]
> The geometry interfaces are intended for other web APIs like the ones listed above, rather than as a general-purpose linear algebra library. The transformation methods, such as [DOMMatrixReadOnly.transformPoint()](Web-API-DOMMatrixReadOnly-transformPoint--93f369d759.md), are provided for convenience and may be significantly slower than equivalent hand-written JavaScript due to internal overhead. For computation-intensive code, profile different approaches and consider using plain JavaScript objects or arrays for intermediate calculations.

## Interfaces

- [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md)
  - : Represents a [transformation matrix](Web-API-WebGL_API-Matrix_math_for_the_web--d2ac1bbd55.md), for operations that translate/move, scale, rotate, skew/shear/slant, and flip graphics, as well as for multiplying/chaining and inverting/undoing those operations.
- [DOMMatrixReadOnly](Web-API-DOMMatrixReadOnly--bdf6670e1a.md)
  - : Read-only version of [DOMMatrix](Web-API-DOMMatrix--9a7c72b90f.md).
- [DOMPoint](Web-API-DOMPoint--d32220380e.md)
  - : Represents a 2D or 3D point in a coordinate system; it includes values for the coordinates in up to three dimensions, as well as an optional perspective value.
- [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md)
  - : Read-only version of [DOMPoint](Web-API-DOMPoint--d32220380e.md).
- [DOMQuad](Web-API-DOMQuad--348fa29369.md)
  - : Represents a collection of four [DOMPoint](Web-API-DOMPoint--d32220380e.md) objects defining the corners of a [quadrilateral](https://en.wikipedia.org/wiki/Quadrilateral).
- [DOMRect](Web-API-DOMRect--644afed58e.md)
  - : Represents the size and position of a rectangle.
- [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly)
  - : Read-only version of [DOMRect](Web-API-DOMRect--644afed58e.md).

## Examples

The [Path2D.addPath()](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/addPath) and [CanvasPattern.setTransform()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern/setTransform) articles have examples that use some of the geometry interfaces.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geometry_interfaces)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Geometry_interfaces)

## See also

- [Path2D.addPath()](https://developer.mozilla.org/en-US/docs/Web/API/Path2D/addPath)
- [CanvasPattern.setTransform()](https://developer.mozilla.org/en-US/docs/Web/API/CanvasPattern/setTransform)
- [CanvasRenderingContext2D.getTransform()](Web-API-CanvasRenderingContext2D-getTransform--700baaccca.md)
- [CanvasRenderingContext2D.setTransform()](Web-API-CanvasRenderingContext2D-setTransform--c0db6b26a1.md)
- [CSSTransformValue.toMatrix()](https://developer.mozilla.org/en-US/docs/Web/API/CSSTransformValue/toMatrix)
- [CSSTransformComponent.toMatrix()](Web-API-CSSTransformComponent-toMatrix--5798f6a330.md)
- [Element.getBoundingClientRect()](Web-API-Element-getBoundingClientRect--9a9c63429b.md)
- [Element.getClientRects()](Web-API-Element-getClientRects--359330b661.md)
- [VideoFrame.visibleRect](https://developer.mozilla.org/en-US/docs/Web/API/VideoFrame/visibleRect)
- [XRLightEstimate](https://developer.mozilla.org/en-US/docs/Web/API/XRLightEstimate)
- [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md)
