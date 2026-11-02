---
title: 'MDN — XRWebGLLayer: framebuffer property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc9a18526e0c3cad0aee2a638e8f6ed072a9c078a6b383ba3e8fb5590be20065
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 465
upstream_status:
- experimental
---

# MDN — XRWebGLLayer: framebuffer property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement: getContext() method](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) · [WebGLRenderingContext: bindFramebuffer() method](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md) · [WebGLRenderingContext: checkFramebufferStatus() method](Web-API-WebGLRenderingContext-checkFramebufferStatus--0b52c4bfea.md) · [WebGLRenderingContext: framebufferRenderbuffer() method](Web-API-WebGLRenderingContext-framebufferRenderbuffer--dd19e93eb9.md) · [WebGLRenderingContext: framebufferTexture2D() method](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md) · [WebGLRenderingContext: getFramebufferAttachmentParameter() method](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/framebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xrwebgllayer/framebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.XRWebGLLayer.framebuffer`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebuffer)*[secure context required]*

The read-only [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md) property
**`framebuffer`** is an opaque [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer)
which is used to buffer the rendered image if the [XR compositor](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) is being used. Otherwise, this property's value is
`null`. The opaque framebuffer is functionally nearly the same as a
standard WebGL framebuffer, except for the differences covered in the section
[How opaque framebuffers are special](#how_opaque_framebuffers_are_special) below.

## Value

A [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) object representing the framebuffer into which the 3D
scene is being rendered, or `null` if the [XR compositor](Web-API-WebXR_Device_API-Fundamentals--58881974ba.md) is disabled for the session.

## Usage notes

### How opaque framebuffers are special

The framebuffer represented by the `framebuffer` property is opaque. As
such, its behavior is different in several ways from a standard WebGL context. These
differences cause the opaque framebuffer to behave more like the default WebGL
framebuffer:

- Opaque framebuffers _may_ support [anti-aliasing](Web-API-XRWebGLLayer-antialias--c02f59c380.md), even under
  WebGL 1.0, which don't normally do so.
- Opaque framebuffers' attachments (buffers and the like) can't be inspected or
  changed. Calling functions such as
  [framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md),
  [framebufferRenderbuffer()](Web-API-WebGLRenderingContext-framebufferRenderbuffer--dd19e93eb9.md),
  [deleteFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteFramebuffer), or
  [getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md)
  on an opaque framebuffer results in the WebGL error `INVALID_OPERATION` (`0x0502`).
- Opaque framebuffers are considered incomplete and are not available for rendering
  other than while executing the [requestAnimationFrame()](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) callback.
  Attempting to clear, draw to, or read from the framebuffer results in a WebGL `INVALID_FRAMEBUFFER_OPERATION` error (`0x0506`).
  Calling [checkFramebufferStatus()](Web-API-WebGLRenderingContext-checkFramebufferStatus--0b52c4bfea.md) on the WebGL context from outside the animation frame
  callback causes the WebGL `FRAMEBUFFER_UNSUPPORTED` error (`0x8CDD`) to be reported.
- Opaque framebuffers initialized with the `depth` property set to `false` will not have a depth buffer and will
  rely on the coordinates alone to determine distance.
- Opaque framebuffers initialized without specifying a `stencil` property will not have a stencil buffer.
- Opaque framebuffers will not have an alpha channel available unless the `alpha` property is `true` when
  creating the layer.
- The XR compositor assumes that opaque framebuffers use colors with premultiplied
  alpha, regardless of whether or not the WebGL context's [`premultipliedAlpha`](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) context
  attribute is set.

> [!NOTE]
> The `depth` and `stencil` properties are
> not required to be supported in order for a browser to be construed as having full
> WebGL support.

### The default configuration of a new framebuffer

Upon creating a new [XRWebGLLayer](Web-API-XRWebGLLayer--c38ddd4e9c.md), its new framebuffer is initialized
just like the default framebuffer for any WebGL interface:

- The color buffer is configured with its clear value set to the color (0, 0, 0, 0)
  (meaning transparent black).
- The depth buffer's clear value is the number 1.0.
- The stencil buffer is filled with 0.

## Examples

This example gets the `XRWebGLLayer` for a session and then passes its
framebuffer into the WebGL context's [bindFramebuffer()](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md) function.

```js
let glLayer = xrSession.renderState.baseLayer;
gl.bindFramebuffer(gl.FRAMEBUFFER, glLayer.framebuffer);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLLayer/framebuffer)

## See also

- [WebXR Device API](Web-API-WebXR_Device_API--c6e2cceb99.md)
