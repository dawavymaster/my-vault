---
title: MDN — EXT_float_blend extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EXT_float_blend
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2892fac04b9e8d9bd7b7a5fecd291c5f51762d964148fd2db7f6809688c618cf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — EXT_float_blend extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_texture_float extension](Web-API-OES_texture_float--e7f0849fe7.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: drawArrays() method](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md) · [WebGLRenderingContext: drawElements() method](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EXT_float_blend) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_float_blend/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_float_blend/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.EXT_float_blend`

## Reference text

The [WebGL API](Web-API-WebGL_API--9deccaa3de.md)'s `EXT_float_blend` extension allows blending and draw buffers with 32-bit floating-point components.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is available to both, [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts. However, to use it, you need to enable the use of 32-bit floating-point draw buffers by enabling the extension [WEBGL_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_color_buffer_float) (for WebGL1) or [EXT_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_float) (for WebGL2). Doing so automatically enables `EXT_float_blend` as well, if and only if `EXT_float_blend` is also supported. Support for `EXT_color_buffer_float` does not imply support for `EXT_float_blend`.

With this extension enabled, calling [drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md) or [drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md) with blending enabled and a draw buffer with 32-bit floating-point components will no longer result in an `INVALID_OPERATION` error.

## Usage notes

On devices that support the `EXT_float_blend` extension, it is automatically, implicitly, enabled when any one or more of [EXT_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_float), [OES_texture_float](Web-API-OES_texture_float--e7f0849fe7.md), or [WEBGL_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_color_buffer_float) are enabled. This ensures that content written before `EXT_float_blend` was exposed by WebGL will function as expected.

## Examples

```js
const gl = canvas.getContext("webgl2");

// enable necessary extensions
gl.getExtension("EXT_color_buffer_float");
gl.getExtension("EXT_float_blend");

const tex = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, tex);

// use floating point format
gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA32F, 1, 1, 0, gl.RGBA, gl.FLOAT, null);

const fb = gl.createFramebuffer();
gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
gl.framebufferTexture2D(
  gl.FRAMEBUFFER,
  gl.COLOR_ATTACHMENT0,
  gl.TEXTURE_2D,
  tex,
  0,
);

// enable blending
gl.enable(gl.BLEND);

gl.drawArrays(gl.POINTS, 0, 1);
// won't throw gl.INVALID_OPERATION with the extension enabled
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_float_blend)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_float_blend)

## See also

- [WebGL API](Web-API-WebGL_API--9deccaa3de.md)
- [Using WebGL extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md)
- [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [EXT_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_float)
- [WEBGL_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_color_buffer_float)
- [WebGLRenderingContext.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)
- [WebGLRenderingContext.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)
