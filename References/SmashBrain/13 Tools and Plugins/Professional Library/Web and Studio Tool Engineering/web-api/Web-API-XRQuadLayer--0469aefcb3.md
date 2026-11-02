---
title: MDN — XRQuadLayer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fcf7e6048050a74daa9436e255ce3922a806065ebc3d4b5189729e1031780615
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
upstream_status:
- experimental
---

# MDN — XRQuadLayer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) · [XRMediaBinding: createQuadLayer() method](Web-API-XRMediaBinding-createQuadLayer--cb5d7aa38e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrquadlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrquadlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRQuadLayer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer)

The **`XRQuadLayer`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is a layer that takes up a flat rectangular space in the virtual environment. An `XRQuadLayer` has no thickness. It is a two-dimensional object positioned and oriented in 3D space. The position of a quad refers to the center of the quad. Only the front of the layer is visible.

`XRQuadLayer` requires the `layers` feature to be enabled for the [XRSession](Web-API-XRSession--dbffcc4638.md). You can request it in [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md).

To create a new `XRQuadLayer`, call either:

- [XRWebGLBinding.createQuadLayer()](Web-API-XRWebGLBinding-createQuadLayer--1baf07f991.md) for a WebGL opaque texture quad layer, or
- [XRMediaBinding.createQuadLayer()](Web-API-XRMediaBinding-createQuadLayer--cb5d7aa38e.md) for an HTML [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) playback quad layer.

To present layers to the XR device, add them to the `layers` render state using [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer)

## Instance properties

_Inherits properties from its parent, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)._

- [XRQuadLayer.height](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer/height) *[experimental]*
  - : Represents the height of the layer in meters.
- [XRQuadLayer.space](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer/space) *[experimental]*
  - : An [XRSpace](Web-API-XRSpace--ea67420025.md) representing the layer's spatial relationship with the user's physical environment.
- [XRQuadLayer.transform](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer/transform) *[experimental]*
  - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) representing the offset and orientation relative to `space`.
- [XRQuadLayer.width](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer/width) *[experimental]*
  - : Represents the width of the layer in meters.

## Instance methods

_Inherits methods from its parents, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) and [EventTarget](Web-API-EventTarget--2559768534.md)_.

## Events

- [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer/redraw_event) *[experimental]*
  - : Sent to the `XRQuadLayer` object when the underlying resources of the layer are lost or when the XR Compositor can no longer reproject the layer. If this event is sent, authors should redraw the content of the layer in the next XR animation frame.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRQuadLayer)

## See also

- [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer)
- [EventTarget](Web-API-EventTarget--2559768534.md)
- [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)
- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md)
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md)
- [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)
