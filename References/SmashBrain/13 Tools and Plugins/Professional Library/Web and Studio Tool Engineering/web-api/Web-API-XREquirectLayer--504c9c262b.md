---
title: MDN — XREquirectLayer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b684fb15f0ade95a3717b0bc3ec922c6a450f9fcf8a6adea01d998e712e84ec5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
upstream_status:
- experimental
---

# MDN — XREquirectLayer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XRMediaBinding: createEquirectLayer() method](Web-API-XRMediaBinding-createEquirectLayer--577c68e006.md) · [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrequirectlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrequirectlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XREquirectLayer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer)

The **`XREquirectLayer`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is a layer that maps [equirectangular](https://en.wikipedia.org/wiki/Equirectangular_projection) coded data onto the inside of a sphere.

`XREquirectLayer` requires the `layers` feature to be enabled for the [XRSession](Web-API-XRSession--dbffcc4638.md). You can request it in [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md).

To create a new `XREquirectLayer`, call either:

- [XRWebGLBinding.createEquirectLayer()](Web-API-XRWebGLBinding-createEquirectLayer--3154e63557.md) for a WebGL opaque texture layer, or
- [XRMediaBinding.createEquirectLayer()](Web-API-XRMediaBinding-createEquirectLayer--577c68e006.md) for an HTML [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) playback layer.

To present layers to the XR device, add them to the `layers` render state using [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer)

## Instance properties

_Inherits properties from its parent, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)._

- [XREquirectLayer.centralHorizontalAngle](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/centralHorizontalAngle) *[experimental]*
  - : A number indicating the central horizontal angle in radians for the sphere.
- [XREquirectLayer.lowerVerticalAngle](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/lowerVerticalAngle) *[experimental]*
  - : A number indicating the lower vertical angle in radians for the sphere.
- [XREquirectLayer.radius](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/radius) *[experimental]*
  - : A number indicating the radius of the sphere.
- [XREquirectLayer.space](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/space) *[experimental]*
  - : An [XRSpace](Web-API-XRSpace--ea67420025.md) representing the layer's spatial relationship with the user's physical environment.
- [XREquirectLayer.transform](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/transform) *[experimental]*
  - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) representing the offset and orientation relative to `space`.
- [XREquirectLayer.upperVerticalAngle](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/upperVerticalAngle) *[experimental]*
  - : A number indicating the upper vertical angle in radians for the sphere.

## Instance methods

_Inherits methods from its parents, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) and [EventTarget](Web-API-EventTarget--2559768534.md)_.

## Events

- [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer/redraw_event) *[experimental]*
  - : Sent to the `XREquirectLayer` object when the underlying resources of the layer are lost or when the XR Compositor can no longer reproject the layer. If this event is sent, authors should redraw the content of the layer in the next XR animation frame.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XREquirectLayer)

## See also

- [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer)
- [EventTarget](Web-API-EventTarget--2559768534.md)
- [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md)
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md)
- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)
- [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)
