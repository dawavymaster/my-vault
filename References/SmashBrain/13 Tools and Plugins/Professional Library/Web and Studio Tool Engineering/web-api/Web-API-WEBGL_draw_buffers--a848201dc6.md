---
title: MDN — WEBGL_draw_buffers extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 28a361eab1db5e0de646e9a7b0d66f7045ca3639fb8268f6b2e416f325bd3cb6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — WEBGL_draw_buffers extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WEBGL_draw_buffers: drawBuffersWEBGL() method](Web-API-WEBGL_draw_buffers-drawBuffersWEBGL--ed2f2781ac.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: framebufferRenderbuffer() method](Web-API-WebGLRenderingContext-framebufferRenderbuffer--dd19e93eb9.md) · [WebGLRenderingContext: framebufferTexture2D() method](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md) · [WebGLRenderingContext: getFramebufferAttachmentParameter() method](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_draw_buffers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_draw_buffers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.WEBGL_draw_buffers`

## Reference text

The **`WEBGL_draw_buffers`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and enables a fragment shader to write to several textures, which is useful for [deferred shading](https://hacks.mozilla.org/2014/01/webgl-deferred-shading/), for example.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is only available to [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts. In [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md), the functionality of this extension is available on the WebGL2 context by default. In WebGL 2, the constants are available without the "WEBGL" suffix and the new GLSL built-ins require GLSL `#version 300 es`.

## Constants

This extension exposes new constants, which can be used in the [gl.framebufferRenderbuffer()](Web-API-WebGLRenderingContext-framebufferRenderbuffer--dd19e93eb9.md), [gl.framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md), [gl.getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md) [ext.drawBuffersWEBGL()](Web-API-WEBGL_draw_buffers-drawBuffersWEBGL--ed2f2781ac.md), and [gl.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) methods.

- `ext.COLOR_ATTACHMENT0_WEBGL`, `ext.COLOR_ATTACHMENT1_WEBGL`, `ext.COLOR_ATTACHMENT2_WEBGL`, `ext.COLOR_ATTACHMENT3_WEBGL`, `ext.COLOR_ATTACHMENT4_WEBGL`, `ext.COLOR_ATTACHMENT5_WEBGL`, `ext.COLOR_ATTACHMENT6_WEBGL`, `ext.COLOR_ATTACHMENT7_WEBGL`, `ext.COLOR_ATTACHMENT8_WEBGL`, `ext.COLOR_ATTACHMENT9_WEBGL`, `ext.COLOR_ATTACHMENT10_WEBGL`, `ext.COLOR_ATTACHMENT11_WEBGL`, `ext.COLOR_ATTACHMENT12_WEBGL`, `ext.COLOR_ATTACHMENT13_WEBGL`, `ext.COLOR_ATTACHMENT14_WEBGL`, `ext.COLOR_ATTACHMENT15_WEBGL`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying a color buffer.
- `ext.DRAW_BUFFER0_WEBGL`, `ext.DRAW_BUFFER1_WEBGL`, `ext.DRAW_BUFFER2_WEBGL`, `ext.DRAW_BUFFER3_WEBGL`, `ext.DRAW_BUFFER4_WEBGL`, `ext.DRAW_BUFFER5_WEBGL`, `ext.DRAW_BUFFER6_WEBGL`, `ext.DRAW_BUFFER7_WEBGL`, `ext.DRAW_BUFFER8_WEBGL ext.DRAW_BUFFER9_WEBGL`, `ext.DRAW_BUFFER10_WEBGL`, `ext.DRAW_BUFFER11_WEBGL`, `ext.DRAW_BUFFER12_WEBGL`, `ext.DRAW_BUFFER13_WEBGL`, `ext.DRAW_BUFFER14_WEBGL`, `ext.DRAW_BUFFER15_WEBGL`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) returning a draw buffer.
- `ext.MAX_COLOR_ATTACHMENTS_WEBGL`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the maximum number of framebuffer color attachment points.
- `ext.MAX_DRAW_BUFFERS_WEBGL`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the maximum number of draw buffers.

## Instance methods

This extension exposes one new method.

- [ext.drawBuffersWEBGL()](Web-API-WEBGL_draw_buffers-drawBuffersWEBGL--ed2f2781ac.md)
  - : Defines the draw buffers to which all fragment colors are written. (When using [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md), this method is available as [gl.drawBuffers()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawBuffers) by default).

## Examples

Enabling the extension:

```js
const ext = gl.getExtension("WEBGL_draw_buffers");
```

Binding multiple textures (to a `tx[]` array) to different framebuffer color attachments:

```js
const fb = gl.createFramebuffer();
gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
gl.framebufferTexture2D(
  gl.FRAMEBUFFER,
  ext.COLOR_ATTACHMENT0_WEBGL,
  gl.TEXTURE_2D,
  tx[0],
  0,
);
gl.framebufferTexture2D(
  gl.FRAMEBUFFER,
  ext.COLOR_ATTACHMENT1_WEBGL,
  gl.TEXTURE_2D,
  tx[1],
  0,
);
gl.framebufferTexture2D(
  gl.FRAMEBUFFER,
  ext.COLOR_ATTACHMENT2_WEBGL,
  gl.TEXTURE_2D,
  tx[2],
  0,
);
gl.framebufferTexture2D(
  gl.FRAMEBUFFER,
  ext.COLOR_ATTACHMENT3_WEBGL,
  gl.TEXTURE_2D,
  tx[3],
  0,
);
```

Mapping the color attachments to draw buffer slots that the fragment shader will write to using `gl_FragData`:

```js
ext.drawBuffersWEBGL([
  ext.COLOR_ATTACHMENT0_WEBGL, // gl_FragData[0]
  ext.COLOR_ATTACHMENT1_WEBGL, // gl_FragData[1]
  ext.COLOR_ATTACHMENT2_WEBGL, // gl_FragData[2]
  ext.COLOR_ATTACHMENT3_WEBGL, // gl_FragData[3]
]);
```

Shader code that writes to multiple textures:

```html
<script type="x-shader/x-fragment">
  #extension GL_EXT_draw_buffers : require

  precision highp float;

  void main(void) {
    gl_FragData[0] = vec4(0.25);
    gl_FragData[1] = vec4(0.5);
    gl_FragData[2] = vec4(0.75);
    gl_FragData[3] = vec4(1.0);
  }
</script>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_draw_buffers)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGL2RenderingContext.drawBuffers()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawBuffers)
- [WebGL deferred shading - Mozilla Hacks blog](https://hacks.mozilla.org/2014/01/webgl-deferred-shading/)
