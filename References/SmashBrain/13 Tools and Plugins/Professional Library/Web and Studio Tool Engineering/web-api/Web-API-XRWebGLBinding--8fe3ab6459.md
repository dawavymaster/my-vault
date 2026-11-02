---
title: MDN — XRWebGLBinding
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 360348ee242975e64adc7ef7487d2884ed3ecd73ce1805d2860ffd80363dd3a1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
upstream_status:
- experimental
---

# MDN — XRWebGLBinding

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLTexture](Web-API-WebGLTexture--92701306de.md) · [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) · [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) · [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebglbinding/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRWebGLBinding`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding)

The **`XRWebGLBinding`** interface is used to create layers that have a GPU backend.

## Constructor

- [XRWebGLBinding()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/XRWebGLBinding) *[experimental]*
  - : Creates a new `XRWebGLBinding` object for the specified XR session and WebGL rendering context.

## Instance properties

- [XRWebGLBinding.nativeProjectionScaleFactor](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/nativeProjectionScaleFactor) *[read-only]* *[experimental]*
  - : The `scaleFactor` that was passed in during the construction of the projection layer. The native buffer size is scaled by this number.

## Instance methods

- [XRWebGLBinding.createCubeLayer()](Web-API-XRWebGLBinding-createCubeLayer--d7783f538b.md) *[experimental]*
  - : Returns an [XRCubeLayer](Web-API-XRCubeLayer--e95a82b55f.md) object, which is a layer that renders directly from a [cubemap](https://en.wikipedia.org/wiki/Cube_mapping), and projects it onto the inside faces of a cube.
- [XRWebGLBinding.createCylinderLayer()](Web-API-XRWebGLBinding-createCylinderLayer--a561aa85fa.md) *[experimental]*
  - : Returns an [XRCylinderLayer](Web-API-XRCylinderLayer--b491a546b6.md) object which is a layer that takes up a curved rectangular space in the virtual environment.
- [XRWebGLBinding.createEquirectLayer()](Web-API-XRWebGLBinding-createEquirectLayer--3154e63557.md) *[experimental]*
  - : Returns an [XREquirectLayer](Web-API-XREquirectLayer--504c9c262b.md) object which is a layer that maps [equirectangular](https://en.wikipedia.org/wiki/Equirectangular_projection) coded data onto the inside of a sphere.
- [XRWebGLBinding.createProjectionLayer()](Web-API-XRWebGLBinding-createProjectionLayer--fe88b47c24.md) *[experimental]*
  - : Returns an [XRProjectionLayer](Web-API-XRProjectionLayer--2519d99a01.md) object which is a layer that fills the entire view of the observer and is refreshed close to the device's native frame rate.
- [XRWebGLBinding.createQuadLayer()](Web-API-XRWebGLBinding-createQuadLayer--1baf07f991.md) *[experimental]*
  - : Returns an [XRQuadLayer](Web-API-XRQuadLayer--0469aefcb3.md) object which is a two-dimensional object positioned and oriented in 3D space.
- [XRWebGLBinding.getDepthInformation()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getDepthInformation) *[experimental]*
  - : Returns an [XRWebGLDepthInformation](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLDepthInformation) object containing WebGL depth information.
- [XRWebGLBinding.getReflectionCubeMap()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getReflectionCubeMap) *[experimental]*
  - : Returns a [WebGLTexture](Web-API-WebGLTexture--92701306de.md) object containing a reflection cube map texture.
- [XRWebGLBinding.getSubImage()](Web-API-XRWebGLBinding-getSubImage--9f533417b1.md) *[experimental]*
  - : Returns an [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) object representing the WebGL texture to render.
- [XRWebGLBinding.getViewSubImage()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getViewSubImage) *[experimental]*
  - : Returns an [XRWebGLSubImage](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLSubImage) object representing the WebGL texture to render for an [XRView](Web-API-XRView--69bbf910d9.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding)

## See also

- [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md)
- [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md)
