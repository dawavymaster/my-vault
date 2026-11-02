---
title: MDN — XRWebGLLayer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3cac722234c436769c20b3aa91c64b417468a5bb02b75adcccb14bfd662c472f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 568
upstream_status:
- experimental
---

# MDN — XRWebGLLayer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: bindFramebuffer() method](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md) · [WebGLRenderingContext: viewport() method](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [Getting started with WebGL](Web-API-WebGL_API-Tutorial-Getting_started_with_WebGL--192f2a8e1b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XRWebGLLayer`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer)

The **`XRWebGLLayer`** interface of the WebXR Device API provides a linkage between the WebXR device (or simulated XR device, in the case of an inline session) and a WebGL context used to render the scene for display on the device. In particular, it provides access to the WebGL framebuffer and viewport to ease access to the context.

Although `XRWebGLLayer` is currently the only type of framebuffer layer supported by [WebGL](Web-API-WebGL_API--9deccaa3de.md), it's entirely possible that future updates to the WebXR specification may allow for other layer types and corresponding image sources.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer)

## Constructor

- [XRWebGLLayer()](Web-API-XRWebGLLayer-XRWebGLLayer--4fd8eea1db.md) *[experimental]*
  - : Creates and returns a new `XRWebGLLayer` object for use by the specified [XRSession](Web-API-XRSession--dbffcc4638.md), using a particular [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) or [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) as the destination context.

## Instance properties

- [antialias](Web-API-XRWebGLLayer-antialias--c02f59c380.md) *[read-only]* *[experimental]*
  - : A Boolean value indicating whether or not the WebGL context's framebuffer supports anti-aliasing. The specific type of anti-aliasing is determined by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).
- [fixedFoveation](Web-API-XRWebGLLayer-fixedFoveation--9ff0a89556.md) *[experimental]*
  - : A number indicating the amount of foveation used by the XR compositor. Fixed Foveated Rendering (FFR) renders the edges of the eye textures at a lower resolution than the center and reduces the GPU load.
- [framebuffer](Web-API-XRWebGLLayer-framebuffer--e32985e6ba.md) *[read-only]* *[experimental]*
  - : Returns a [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) suitable for passing into the [bindFrameBuffer()](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md) method.
- [framebufferWidth](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebufferWidth) *[read-only]* *[experimental]*
  - : Returns the width of the `XRWebGLLayer`'s framebuffer.
- [framebufferHeight](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebufferHeight) *[read-only]* *[experimental]*
  - : Returns the height of the layer's framebuffer.
- [ignoreDepthValues](Web-API-XRWebGLLayer-ignoreDepthValues--2e382bb2d1.md) *[read-only]* *[experimental]*
  - : A Boolean which Indicates whether or not the [WebXR compositor](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) should make use of the contents of the layer's depth buffer while compositing the scene.

## Static methods

- [getNativeFramebufferScaleFactor()](Web-API-XRWebGLLayer-getNativeFramebufferScaleFactor_static--a694c91206.md) *[experimental]*
  - : Returns the scaling factor that can be used to scale the resolution of the recommended WebGL framebuffer resolution to the rendering device's native resolution.

## Instance methods

- [getViewport()](Web-API-XRWebGLLayer-getViewport--d88b51099c.md) *[experimental]*
  - : Returns a new [XRViewport](Web-API-XRViewport--57e0d1904c.md) instance representing the position, width, and height to which the [WebGL context's viewport](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) must be set to contain drawing to the area of the framebuffer designated for the specified view's contents. In this way, for example, the rendering of the left eye's point of view and of the right eye's point of view are each placed into the correct parts of the framebuffer.

## Examples

### Binding the layer to a WebGL context

This snippet, taken from [Drawing a frame](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) in our "Movement and motion" WebXR example, shows how the `XRWebGLLayer` is obtained from the [XRSession](Web-API-XRSession--dbffcc4638.md) object's rendering state and is then bound as the current rendering WebGL framebuffer by calling the WebGL [bindFrameBuffer()](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md) function.

```js
let glLayer = xrSession.renderState.baseLayer;
gl.bindFrameBuffer(gl.FRAMEBUFFER, glLayer.framebuffer);
```

### Rendering every view in a frame

Each time the GPU is ready to render the scene to the XR device, the XR runtime calls the function you specified when you called the [XRSession](Web-API-XRSession--dbffcc4638.md) method [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) to ask to render the frame.

That function receives as input an [XRFrame](Web-API-XRFrame--5189242084.md) which encapsulates the data needed to render the frame. This information includes the pose (an [XRViewerPose](Web-API-XRViewerPose--271fc75230.md) object) that describes the position and facing direction of the viewer within the scene as well as a list of [XRView](Web-API-XRView--69bbf910d9.md) objects, each representing one perspective on the scene. In current WebXR implementations, there will never be more than two entries in this list: one describing the position and viewing angle of the left eye and another doing the same for the right.

```js
let pose = xrFrame.getViewerPose(xrReferenceSpace);

if (pose) {
  const glLayer = xrSession.renderState.baseLayer;
  gl.bindFrameBuffer(gl.FRAMEBUFFER, glLayer.framebuffer);

  for (const view of pose.views) {
    const viewport = glLayer.getViewport(view);
    gl.viewport(viewport.x, viewport.y, viewport.width, viewport.height);

    /* Render the view */
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
- [Getting started with WebGL](Web-API-WebGL_API-Tutorial-Getting_started_with_WebGL--192f2a8e1b.md)
- [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md)
- [Drawing a frame](Web-API-WebXR_Device_API-Movement_and_motion--60b773f5bf.md) in our "Movement and motion" WebXR example
