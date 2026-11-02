---
title: MDN — XRCylinderLayer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: daf22c8f9b36b7f492964c99fca84dce3d244d036153f7f69b91cf72c80d6e5b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
upstream_status:
- experimental
---

# MDN — XRCylinderLayer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) · [XRMediaBinding: createCylinderLayer() method](Web-API-XRMediaBinding-createCylinderLayer--f549d44ded.md) · [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcylinderlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcylinderlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRCylinderLayer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer)

The **`XRCylinderLayer`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is a layer that takes up a curved rectangular space in the virtual environment. Only the front of the layer is visible.

`XRCylinderLayer` requires the `layers` feature to be enabled for the [XRSession](Web-API-XRSession--dbffcc4638.md). You can request it in [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md).

To create a new `XRCylinderLayer`, call either:

- [XRWebGLBinding.createCylinderLayer()](Web-API-XRWebGLBinding-createCylinderLayer--a561aa85fa.md) for a WebGL opaque texture layer, or
- [XRMediaBinding.createCylinderLayer()](Web-API-XRMediaBinding-createCylinderLayer--f549d44ded.md) for an HTML [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) playback layer.

To present layers to the XR device, add them to the `layers` render state using [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer)

## Instance properties

_Inherits properties from its parent, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)._

- [XRCylinderLayer.aspectRatio](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/aspectRatio) *[experimental]*
  - : A number indicating the ratio of the visible cylinder section. It is the ratio of the width of the visible section of the cylinder divided by its height. The width is calculated by multiplying the `radius` with the `centralAngle`.
- [XRCylinderLayer.centralAngle](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/centralAngle) *[experimental]*
  - : A number indicating the angle in radians of the visible section of the cylinder.
- [XRCylinderLayer.radius](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/radius) *[experimental]*
  - : A number indicating the radius of the cylinder.
- [XRCylinderLayer.space](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/space) *[experimental]*
  - : An [XRSpace](Web-API-XRSpace--ea67420025.md) representing the layer's spatial relationship with the user's physical environment.
- [XRCylinderLayer.transform](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/transform) *[experimental]*
  - : An [XRRigidTransform](Web-API-XRRigidTransform--33fbef5b34.md) representing the offset and orientation relative to `space`.

## Instance methods

_Inherits methods from its parents, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) and [EventTarget](Web-API-EventTarget--2559768534.md)_.

## Events

- [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer/redraw_event) *[experimental]*
  - : Sent to the `XRCylinderLayer` object when the underlying resources of the layer are lost or when the XR Compositor can no longer reproject the layer. If this event is sent, authors should redraw the content of the layer in the next XR animation frame.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCylinderLayer)

## See also

- [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer)
- [EventTarget](Web-API-EventTarget--2559768534.md)
- [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)
- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md)
- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)
- [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)
