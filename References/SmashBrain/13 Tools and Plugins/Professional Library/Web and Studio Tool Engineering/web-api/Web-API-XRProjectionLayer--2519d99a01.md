---
title: MDN — XRProjectionLayer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a697f222524a4be44664ee91ab78187e0b2c6cbc60aba3832f81dbb6f3ed9094
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 200
upstream_status:
- experimental
---

# MDN — XRProjectionLayer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) · [XRProjectionLayer: fixedFoveation property](Web-API-XRProjectionLayer-fixedFoveation--0ee908c213.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrprojectionlayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrprojectionlayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRProjectionLayer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer)

The **`XRProjectionLayer`** interface of the [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) is a layer that fills the entire view of the observer and is refreshed close to the device's native frame rate.

`XRProjectionLayer` is supported by all [XRSession](Web-API-XRSession--dbffcc4638.md) objects (no `layers` feature descriptor is needed).

To create a new `XRProjectionLayer`, call [XRWebGLBinding.createProjectionLayer()](Web-API-XRWebGLBinding-createProjectionLayer--fe88b47c24.md).
To present layers to the XR device, add them to the `layers` render state using [XRSession.updateRenderState()](Web-API-XRSession-updateRenderState--ef80f775a5.md).

`XRProjectionLayer` objects don't have an associated [XRSpace](Web-API-XRSpace--ea67420025.md), because they render to the full frame.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer)

## Instance properties

_Inherits properties from its parent, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [XRProjectionLayer.fixedFoveation](Web-API-XRProjectionLayer-fixedFoveation--0ee908c213.md) *[experimental]*
  - : A number indicating the amount of foveation used by the XR compositor for the layer. Fixed Foveated Rendering (FFR) renders the edges of the eye textures at a lower resolution than the center and reduces the GPU load.
- [XRProjectionLayer.ignoreDepthValues](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer/ignoreDepthValues) *[read-only]* *[experimental]*
  - : A boolean indicating that the XR compositor is not making use of depth buffer values when rendering the layer.
- [XRProjectionLayer.textureArrayLength](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer/textureArrayLength) *[read-only]* *[experimental]*
  - : The layer's layer count for array textures when using `texture-array` as the `textureType`.
- [XRProjectionLayer.textureHeight](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer/textureHeight) *[read-only]* *[experimental]*
  - : The height in pixels of the color textures of this layer.
- [XRProjectionLayer.textureWidth](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer/textureWidth) *[read-only]* *[experimental]*
  - : The width in pixels of the color textures of this layer.

## Instance methods

_Inherits methods from its parents, [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer) and [EventTarget](Web-API-EventTarget--2559768534.md)_.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRProjectionLayer)

## See also

- [XRLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRLayer)
- [EventTarget](Web-API-EventTarget--2559768534.md)
- [XRCompositionLayer](https://developer.mozilla.org/en-US/docs/Web/API/XRCompositionLayer)
- [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)
- [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md)
- [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md)
- [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md)
