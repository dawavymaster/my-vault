---
title: 'MDN — WebGLRenderingContext: framebufferRenderbuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferRenderbuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66e67fc8342aafbbfe0b59c1479c3fae696056628124ca81a8ef04cb9b92f9d4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — WebGLRenderingContext: framebufferRenderbuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WEBGL_draw_buffers extension](Web-API-WEBGL_draw_buffers--a848201dc6.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferRenderbuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/framebufferrenderbuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/framebufferrenderbuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.framebufferRenderbuffer`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.framebufferRenderbuffer()`**
method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) attaches a
[WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer) object to a [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) object.

## Syntax

```js-nolint
framebufferRenderbuffer(target, attachment, renderbuffertarget, renderbuffer)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) for the framebuffer.
    Possible values:
    - `gl.FRAMEBUFFER`
      - : Collection buffer data storage of color, alpha,
        depth and stencil buffers used to render an image.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.DRAW_FRAMEBUFFER`
      - : Equivalent to `gl.FRAMEBUFFER`.
        Used as a destination for drawing, rendering, clearing, and writing operations.
    - `gl.READ_FRAMEBUFFER`
      - : Used as a source for reading operations.

- `attachment`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the attachment point for the render buffer.
    Possible values:
    - `gl.COLOR_ATTACHMENT0`: color buffer.
    - `gl.DEPTH_ATTACHMENT`: depth buffer.
    - `gl.DEPTH_STENCIL_ATTACHMENT`: depth and stencil buffer.
    - `gl.STENCIL_ATTACHMENT`: stencil buffer.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.COLOR_ATTACHMENT1 gl.COLOR_ATTACHMENT2 gl.COLOR_ATTACHMENT3 gl.COLOR_ATTACHMENT4 gl.COLOR_ATTACHMENT5 gl.COLOR_ATTACHMENT6 gl.COLOR_ATTACHMENT7 gl.COLOR_ATTACHMENT8 gl.COLOR_ATTACHMENT9 gl.COLOR_ATTACHMENT10 gl.COLOR_ATTACHMENT11 gl.COLOR_ATTACHMENT12 gl.COLOR_ATTACHMENT13 gl.COLOR_ATTACHMENT14 gl.COLOR_ATTACHMENT15`

    When using the [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md) extension:
    - `ext.COLOR_ATTACHMENT0_WEBGL` (same as
      `gl.COLOR_ATTACHMENT0`)
    - `ext.COLOR_ATTACHMENT1_WEBGL ext.COLOR_ATTACHMENT2_WEBGL ext.COLOR_ATTACHMENT3_WEBGL ext.COLOR_ATTACHMENT4_WEBGL ext.COLOR_ATTACHMENT5_WEBGL ext.COLOR_ATTACHMENT6_WEBGL ext.COLOR_ATTACHMENT7_WEBGL ext.COLOR_ATTACHMENT8_WEBGL ext.COLOR_ATTACHMENT9_WEBGL ext.COLOR_ATTACHMENT10_WEBGL ext.COLOR_ATTACHMENT11_WEBGL ext.COLOR_ATTACHMENT12_WEBGL ext.COLOR_ATTACHMENT13_WEBGL ext.COLOR_ATTACHMENT14_WEBGL ext.COLOR_ATTACHMENT15_WEBGL`

- `renderbuffertarget`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) for the render buffer.
    Possible values:
    - `gl.RENDERBUFFER`
      - : Buffer data storage for single images in a renderable internal format.

- `renderbuffer`
  - : A [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer) object to attach.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- A `gl.INVALID_ENUM` error is thrown if `target` is not
  `gl.FRAMEBUFFER`, `gl.DRAW_FRAMEBUFFER`, or
  `gl.READ_FRAMEBUFFER`.
- A `gl.INVALID_ENUM` error is thrown if `renderbuffertarget` is
  not `gl.RENDERBUFFER`.
- A `gl.INVALID_ENUM` error is thrown if `attachment` is not one
  of the allowed enums.

## Examples

```js
gl.framebufferRenderbuffer(
  gl.FRAMEBUFFER,
  gl.COLOR_ATTACHMENT0,
  gl.RENDERBUFFER,
  renderbuffer,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferRenderbuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferRenderbuffer)

## See also

- [WebGLRenderingContext.createFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createFramebuffer)
- [WebGLRenderingContext.deleteFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteFramebuffer)
- [WebGLRenderingContext.isFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isFramebuffer)
- Other buffers: [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer), [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
- [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)
