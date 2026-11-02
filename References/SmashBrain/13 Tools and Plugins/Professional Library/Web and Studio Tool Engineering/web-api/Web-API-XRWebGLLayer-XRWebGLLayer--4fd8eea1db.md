---
title: 'MDN — XRWebGLLayer: XRWebGLLayer() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/XRWebGLLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5508151c275b4d408970e5dfcc73d64ccc4bb5d6350e47f11abe67fb3e8aa52c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 478
upstream_status:
- experimental
---

# MDN — XRWebGLLayer: XRWebGLLayer() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: isContextLost() method](Web-API-WebGLRenderingContext-isContextLost--66bbd316a4.md) · [Getting started with WebGL](Web-API-WebGL_API-Tutorial-Getting_started_with_WebGL--192f2a8e1b.md) · [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/XRWebGLLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/xrwebgllayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/xrwebgllayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.XRWebGLLayer.XRWebGLLayer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/XRWebGLLayer)*[secure context required]*

The [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md) **`XRWebGLLayer()`** constructor creates and
returns a new [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) object, providing the linkage between the
WebXR device and the WebGL graphics layer used to render the 3D scene.

## Syntax

```js-nolint
new XRWebGLLayer(session, context)
new XRWebGLLayer(session, context, options)
```

### Parameters

- `session`
  - : An [XRSession](Web-API-XRSession--dbffcc4638.md) object specifying the WebXR session which will be
    rendered using the WebGL context.
- `context`
  - : A [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) or [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md)
    identifying the WebGL drawing context to use for rendering the scene for the specified
    WebXR session.
- `options` *[optional]*
  - : An object providing configuration options for the new `XRWebGLLayer`. The available options
    are:
    - `alpha`
      - : The frame buffer's color buffer will be established with an alpha channel if the `alpha` Boolean property is `true`. Otherwise, the color buffer will not have an alpha channel. The default value is `true`.
    - `antialias`
      - : A Boolean value which is `true` if anti-aliasing is to be used when rendering in the context; otherwise `false`. The browser selects the anti-aliasing method to use; there is no support for requesting a specific mode yet. The default value is `true`.
    - `depth`
      - : A Boolean value which, if `true`, requests that the new layer have a depth buffer; otherwise, no depth layer is allocated. The default is `true`.
    - `framebufferScaleFactor`
      - : A floating-point value which is used to scale the image during compositing, with a value of 1.0 represents the default pixel size for the frame buffer. The static [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) function [XRWebGLLayer.getNativeFramebufferScaleFactor()](Web-API-XRWebGLLayer-getNativeFramebufferScaleFactor_static--a694c91206.md) returns the scale that would result in a 1:1 pixel ratio, thereby ensuring that the rendering is occurring at the device's native resolution. The default is 1.0.
    - `ignoreDepthValues`
      - : A Boolean value which indicates whether or not to ignore the contents of the depth buffer while compositing the scene. The default is `false`.
    - `stencil`
      - : A Boolean value which, if `true`, requests that the new layer include a stencil buffer. Otherwise, no stencil buffer is allocated. The default is `false`.

### Return value

A newly-created [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) which links the specified
[XRSession](Web-API-XRSession--dbffcc4638.md) to the WebGL context given by `context`, which will
be used as the renderer for the session. Any options specified in `layerInit`
are used to tailor the rendering system's configuration.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the new `XRWebGLLayer` could not be created due to one of a number of
    possible state errors:
    - The [XRSession](Web-API-XRSession--dbffcc4638.md) specified by `session` has already been
      stopped.
    - The specified WebGL context, `context`, [has been lost](Web-API-WebGLRenderingContext-isContextLost--66bbd316a4.md) for any reason, such as a GPU switch or reset.
    - The specified `session` is immersive but the `context` is
      not WebXR compatible.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the resources (including memory buffers) needed for the layer to operate could not
    be allocated.

## Examples

In this example, a new [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) is created for a WebXR session,
`xrSession`.

```js
xrSession.updateRenderState({
  baseLayer: new XRWebGLLayer(xrSession, gl, {
    alpha: false,
    antialias: false,
    depth: false,
    framebufferScaleFactor: 0.5,
    ignoreDepthValues: true,
    stencil: false,
  }),
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/XRWebGLLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/XRWebGLLayer)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Getting started with WebGL](Web-API-WebGL_API-Tutorial-Getting_started_with_WebGL--192f2a8e1b.md)
- [Handling lost context in WebGL](https://wikis.khronos.org/webgl/HandlingContextLost): Khronos WebGL wiki
