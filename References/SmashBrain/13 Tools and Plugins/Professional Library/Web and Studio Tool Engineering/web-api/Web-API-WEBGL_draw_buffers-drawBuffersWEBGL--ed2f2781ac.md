---
title: 'MDN — WEBGL_draw_buffers: drawBuffersWEBGL() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers/drawBuffersWEBGL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 530d8c8d3d6adbe94ef2f3cf1a37de7458c9e4987064b94e21c37ef41c805400
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — WEBGL_draw_buffers: drawBuffersWEBGL() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WEBGL_draw_buffers extension](Web-API-WEBGL_draw_buffers--a848201dc6.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: framebufferRenderbuffer() method](Web-API-WebGLRenderingContext-framebufferRenderbuffer--dd19e93eb9.md) · [WebGLRenderingContext: framebufferTexture2D() method](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md) · [WebGLRenderingContext: getFramebufferAttachmentParameter() method](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers/drawBuffersWEBGL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_draw_buffers/drawbufferswebgl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_draw_buffers/drawbufferswebgl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension-method`
- browser-compat: `api.WEBGL_draw_buffers.drawBuffersWEBGL`

## Reference text

The **`WEBGL_draw_buffers.drawBuffersWEBGL()`** method is part
of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and allows you to define
the draw buffers to which all fragment colors are written.

This method is part of the [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md) extension.

> [!NOTE]
> When using [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md),
> this method is available as [gl.drawBuffers()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawBuffers)
> by default and the constants are named `gl.COLOR_ATTACHMENT1` etc. without the "WEBGL" suffix.

## Syntax

```js-nolint
drawBuffersWEBGL(buffers)
```

### Parameters

- `buffers`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) constants defining drawing buffers.
    Possible values:
    - `gl.NONE`: The fragment shader is not written to any color buffer.
    - `gl.BACK`: The fragment shader is written to the back color buffer.
    - `ext.COLOR_ATTACHMENT0_WEBGL` The fragment shader is written the
      n-th color attachment of the framebuffer.
    - `ext.COLOR_ATTACHMENT1_WEBGL`
    - `ext.COLOR_ATTACHMENT2_WEBGL`
    - `ext.COLOR_ATTACHMENT3_WEBGL`
    - `ext.COLOR_ATTACHMENT4_WEBGL`
    - `ext.COLOR_ATTACHMENT5_WEBGL`
    - `ext.COLOR_ATTACHMENT6_WEBGL`
    - `ext.COLOR_ATTACHMENT7_WEBGL`
    - `ext.COLOR_ATTACHMENT8_WEBGL`
    - `ext.COLOR_ATTACHMENT9_WEBGL`
    - `ext.COLOR_ATTACHMENT10_WEBGL`
    - `ext.COLOR_ATTACHMENT11_WEBGL`
    - `ext.COLOR_ATTACHMENT12_WEBGL`
    - `ext.COLOR_ATTACHMENT13_WEBGL`
    - `ext.COLOR_ATTACHMENT14_WEBGL`
    - `ext.COLOR_ATTACHMENT15_WEBGL`

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

See [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md) for more context with this example code.

```js
ext.drawBuffersWEBGL([
  ext.COLOR_ATTACHMENT0_WEBGL, // gl_FragData[0]
  ext.COLOR_ATTACHMENT1_WEBGL, // gl_FragData[1]
  ext.COLOR_ATTACHMENT2_WEBGL, // gl_FragData[2]
  ext.COLOR_ATTACHMENT3_WEBGL, // gl_FragData[3]
]);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers/drawBuffersWEBGL)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers/drawBuffersWEBGL)

## See also

- [WEBGL_draw_buffers](Web-API-WEBGL_draw_buffers--a848201dc6.md)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.framebufferRenderbuffer()](Web-API-WebGLRenderingContext-framebufferRenderbuffer--dd19e93eb9.md)
- [WebGLRenderingContext.framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md)
- [WebGLRenderingContext.getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md)
- [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)
- [WebGL deferred shading - Mozilla Hacks blog](https://hacks.mozilla.org/2014/01/webgl-deferred-shading/)
