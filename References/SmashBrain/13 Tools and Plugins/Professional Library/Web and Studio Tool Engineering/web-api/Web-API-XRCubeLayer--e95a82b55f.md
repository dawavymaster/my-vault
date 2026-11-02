---
title: MDN — XRCubeLayer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67abcb246ea85a608a06ae83daf38e3e9f7b09fb6678d8ec5de619becf4291f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
upstream_status:
- experimental
---

# MDN — XRCubeLayer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) · [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcubelayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrcubelayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRCubeLayer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer)

The **`XRCubeLayer`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is a layer that renders directly from a [cubemap](https://en.wikipedia.org/wiki/Cube_mapping) and projects it onto the inside faces of a cube.

`XRCubeLayer` requires the `layers` feature to be enabled for the [XRSession](Web-API-XRSession--dbffcc4638.md). You can request it in [XRSystem.requestSession()](Web-API-XRSystem-requestSession--c25747df65.md).

To create a new `XRCubeLayer`, call [XRWebGLBinding.createCubeLayer()](Web-API-XRWebGLBinding-createCubeLayer--d7783f538b.md).

To present layers to the XR device, add them to the `layers` render state using [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer)

## Instance properties

_Inherits properties from its parent, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)._

- [XRCubeLayer.space](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer/space) *[experimental]*
  - : An [XRSpace](Web-API-XRSpace--ea67420025.md) representing the layer's spatial relationship with the user's physical environment.
- [XRCubeLayer.orientation](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer/orientation) *[experimental]*
  - : A [DOMPointReadOnly](Web-API-DOMPointReadOnly--180b993b4a.md) representing the orientation relative to the `space` property.

## Instance methods

_Inherits methods from its parents, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) and [EventTarget](Web-API-EventTarget--2559768534.md)_.

## Events

- [redraw](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer/redraw_event) *[experimental]*
  - : Sent to the `XRCubeLayer` object when the underlying resources of the layer are lost or when the XR Compositor can no longer reproject the layer. If this event is sent, authors should redraw the content of the layer in the next XR animation frame.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRCubeLayer)

## See also

- [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer)
- [EventTarget](Web-API-EventTarget--2559768534.md)
- [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)
- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)
- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md)
- [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md)
