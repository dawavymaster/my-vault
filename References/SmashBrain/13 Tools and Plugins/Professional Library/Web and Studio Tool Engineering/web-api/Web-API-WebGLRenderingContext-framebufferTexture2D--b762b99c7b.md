---
title: 'MDN — WebGLRenderingContext: framebufferTexture2D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferTexture2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33f1acd06dd0d3d7d54b8fb323628ce5d6cccafeed4b0a5522b264bb2e062985
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 418
---

# MDN — WebGLRenderingContext: framebufferTexture2D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WEBGL_depth_texture extension](Web-API-WEBGL_depth_texture--046c3f3611.md) · [WEBGL_draw_buffers extension](Web-API-WEBGL_draw_buffers--a848201dc6.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLTexture](Web-API-WebGLTexture--92701306de.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferTexture2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/framebuffertexture2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/framebuffertexture2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.framebufferTexture2D`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.framebufferTexture2D()`** method
of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) attaches a texture to a
[WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer).

## Syntax

```js-nolint
framebufferTexture2D(target, attachment, textarget, texture, level)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target). Possible values:
    - `gl.FRAMEBUFFER`
      - : Collection buffer data storage of color, alpha,
        depth and stencil buffers used to render an image.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.DRAW_FRAMEBUFFER`
      - : Used as a destination for drawing,
        rendering, clearing, and writing operations.
    - `gl.READ_FRAMEBUFFER`
      - : Used as a source for reading operations.

    When binding, `gl.FRAMEBUFFER` sets both the
    `gl.DRAW_FRAMEBUFFER` and `gl.READ_FRAMEBUFFER` binding
    points. When referencing, `gl.FRAMEBUFFER` refers to the
    `gl.DRAW_FRAMEBUFFER` binding

- `attachment`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the attachment point for the
    `texture`. Possible values:
    - `gl.COLOR_ATTACHMENT0`: Attaches the texture to the framebuffer's
      color buffer.
    - `gl.DEPTH_ATTACHMENT`: Attaches the texture to the framebuffer's
      depth buffer.
    - `gl.STENCIL_ATTACHMENT`: Attaches the texture to the framebuffer's
      stencil buffer.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.DEPTH_STENCIL_ATTACHMENT`: depth and stencil buffer.
    - `gl.COLOR_ATTACHMENT1 gl.COLOR_ATTACHMENT2 gl.COLOR_ATTACHMENT3 gl.COLOR_ATTACHMENT4 gl.COLOR_ATTACHMENT5 gl.COLOR_ATTACHMENT6 gl.COLOR_ATTACHMENT7 gl.COLOR_ATTACHMENT8 gl.COLOR_ATTACHMENT9 gl.COLOR_ATTACHMENT10 gl.COLOR_ATTACHMENT11 gl.COLOR_ATTACHMENT12 gl.COLOR_ATTACHMENT13 gl.COLOR_ATTACHMENT14 gl.COLOR_ATTACHMENT15`

    When using the [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md) extension:
    - `ext.COLOR_ATTACHMENT0_WEBGL` (same as
      `gl.COLOR_ATTACHMENT0`)
    - `ext.COLOR_ATTACHMENT1_WEBGL ext.COLOR_ATTACHMENT2_WEBGL ext.COLOR_ATTACHMENT3_WEBGL ext.COLOR_ATTACHMENT4_WEBGL ext.COLOR_ATTACHMENT5_WEBGL ext.COLOR_ATTACHMENT6_WEBGL ext.COLOR_ATTACHMENT7_WEBGL ext.COLOR_ATTACHMENT8_WEBGL ext.COLOR_ATTACHMENT9_WEBGL ext.COLOR_ATTACHMENT10_WEBGL ext.COLOR_ATTACHMENT11_WEBGL ext.COLOR_ATTACHMENT12_WEBGL ext.COLOR_ATTACHMENT13_WEBGL ext.COLOR_ATTACHMENT14_WEBGL ext.COLOR_ATTACHMENT15_WEBGL`

    When using the [WEBGL_depth_texture](Web-API-WEBGL_depth_texture--046c3f3611.md) extension:
    - `gl.DEPTH_STENCIL_ATTACHMENT`: Depth and stencil buffer data storage.

- `textarget`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the texture target. Possible values:
    - `gl.TEXTURE_2D`: A 2D image.
    - `gl.TEXTURE_CUBE_MAP_POSITIVE_X`: Image for the positive X face of
      the cube.
    - `gl.TEXTURE_CUBE_MAP_NEGATIVE_X`: Image for the negative X face of
      the cube.
    - `gl.TEXTURE_CUBE_MAP_POSITIVE_Y`: Image for the positive Y face of
      the cube.
    - `gl.TEXTURE_CUBE_MAP_NEGATIVE_Y`: Image for the negative Y face of
      the cube.
    - `gl.TEXTURE_CUBE_MAP_POSITIVE_Z`: Image for the positive Z face of
      the cube.
    - `gl.TEXTURE_CUBE_MAP_NEGATIVE_Z`: Image for the negative Z face of
      the cube.

- `texture`
  - : A [WebGLTexture](Web-API-WebGLTexture--92701306de.md) object whose image to attach.
- `level`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the mipmap level of the texture image to be
    attached. Must be 0.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- A `gl.INVALID_ENUM` error is thrown if
  - `target` is not `gl.FRAMEBUFFER`.
  - `attachment` is not one of the accepted attachment points.
  - `textarget` is not one of the accepted texture targets.

- A `gl.INVALID_VALUE` error is thrown if `level` is not 0.
- A `gl.INVALID_OPERATION` error is thrown if `texture` isn't 0
  or the name of an existing texture object.

## Examples

```js
gl.framebufferTexture2D(
  gl.FRAMEBUFFER,
  gl.COLOR_ATTACHMENT0,
  gl.TEXTURE_2D,
  texture,
  0,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferTexture2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/framebufferTexture2D)

## See also

- [WebGLRenderingContext.createFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createFramebuffer)
- [WebGLRenderingContext.deleteFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteFramebuffer)
- [WebGLRenderingContext.isFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isFramebuffer)
- Other buffers: [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer), [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
- [WEBGL_depth_texture](Web-API-WEBGL_depth_texture--046c3f3611.md)
- [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)
