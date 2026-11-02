---
title: MDN — EXT_color_buffer_half_float extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_half_float
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 35331da82c54a3948bedb9b0dc87bb2ffd872ad8dc910615e32af1bc4f9e1c7b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — EXT_color_buffer_half_float extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_texture_half_float extension](Web-API-OES_texture_half_float--b5cf946a44.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: getFramebufferAttachmentParameter() method](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md) · [WebGLRenderingContext: renderbufferStorage() method](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_half_float) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_color_buffer_half_float/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_color_buffer_half_float/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.EXT_color_buffer_half_float`

## Reference text

The **`EXT_color_buffer_half_float`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and adds the ability to render to 16-bit floating-point color buffers.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is available to both, [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts. On WebGL 2, it's an alternative to using the [EXT_color_buffer_float](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_float) extension on platforms that support 16-bit floating point render targets but not 32-bit floating point render targets.
>
> The [OES_texture_half_float](Web-API-OES_texture_half_float--b5cf946a44.md) extension implicitly enables this extension.

## Constants

- `ext.RGBA16F_EXT`
  - : RGBA 16-bit floating-point color-renderable format.
- `ext.RGB16F_EXT`
  - : RGB 16-bit floating-point format. In WebGL 1.0, this may be color-renderable (implementation-dependent). In WebGL 2.0, this format is not color-renderable.
- `ext.FRAMEBUFFER_ATTACHMENT_COMPONENT_TYPE_EXT`
  - : Passed to [WebGLRenderingContext.getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md) to get the framebuffer type.
- `ext.UNSIGNED_NORMALIZED_EXT`
  - : The framebuffer contains unsigned fixed-point components.

## Extended methods

This extension extends [WebGLRenderingContext.renderbufferStorage()](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md):

- In WebGL 1.0 contexts, the `internalFormat` parameter now accepts `ext.RGBA16F_EXT` and `ext.RGB16F_EXT`. However, `ext.RGB16F_EXT` support is optional and applications must check framebuffer completeness to determine if it's supported.
- In WebGL 2.0 contexts, the `internalFormat` parameter now accepts `ext.RGBA16F_EXT`. The `RGB16F` format is not color-renderable in WebGL 2.0.

It extends [WebGLRenderingContext.getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md):

- In WebGL 1.0 contexts, the `pname` parameter now accepts `ext.FRAMEBUFFER_ATTACHMENT_COMPONENT_TYPE_EXT`. An `INVALID_OPERATION` error is generated if `attachment` is `DEPTH_STENCIL_ATTACHMENT` and `pname` is `FRAMEBUFFER_ATTACHMENT_COMPONENT_TYPE_EXT`. When `pname` is `ext.FRAMEBUFFER_ATTACHMENT_COMPONENT_TYPE_EXT`, `getFramebufferAttachmentParameter()` returns either `gl.FLOAT` or `gl.UNSIGNED_NORMALIZED_EXT` for floating-point or unsigned fixed-point components respectively.

## Examples

```js
const ext = gl.getExtension("EXT_color_buffer_half_float");

gl.renderbufferStorage(gl.RENDERBUFFER, ext.RGBA16F_EXT, 256, 256);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_half_float)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_color_buffer_half_float)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.renderbufferStorage()](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md)
- [OES_texture_half_float](Web-API-OES_texture_half_float--b5cf946a44.md)
