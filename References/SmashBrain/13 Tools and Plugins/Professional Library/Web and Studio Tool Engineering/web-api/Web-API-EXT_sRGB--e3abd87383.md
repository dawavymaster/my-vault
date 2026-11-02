---
title: MDN — EXT_sRGB extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EXT_sRGB
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2b4039dd83262c8a31da13c1edc2a270717d34e172584165781f8a3f72d65cdd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — EXT_sRGB extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: getFramebufferAttachmentParameter() method](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md) · [WebGLRenderingContext: renderbufferStorage() method](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md) · [WebGLRenderingContext: texImage2D() method](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md) · [WebGLRenderingContext: texSubImage2D() method](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EXT_sRGB) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_srgb/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_srgb/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.EXT_sRGB`

## Reference text

The **`EXT_sRGB`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and adds sRGB support to textures and framebuffer objects.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is only available to [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts. In [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md), the functionality of this extension is available on the WebGL2 context by default. The constants in WebGL2 are: `gl.SRGB`, `gl.SRGB8`, `gl.SRGB8_ALPHA8` and `gl.FRAMEBUFFER_ATTACHMENT_COLOR_ENCODING`.

## Constants

This extension exposes the following constants, which can be used in the [texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md), [texSubImage2D()](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md), [renderbufferStorage()](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md) and [getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md) methods.

- `ext.SRGB_EXT`
  - : Unsized sRGB format that leaves the precision up to the driver.
- `ext.SRGB_ALPHA_EXT`
  - : Unsized sRGB format with unsized alpha component.
- `ext.SRGB8_ALPHA8_EXT`
  - : Sized (8-bit) sRGB and alpha formats.
- `ext.FRAMEBUFFER_ATTACHMENT_COLOR_ENCODING_EXT`
  - : Returns the framebuffer color encoding (`gl.LINEAR` or `ext.SRGB_EXT`).

## Examples

```js
const ext = gl.getExtension("EXT_sRGB");

const texture = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, texture);

gl.texImage2D(
  gl.TEXTURE_2D,
  0,
  ext.SRGB_EXT,
  512,
  512,
  0,
  ext.SRGB_EXT,
  gl.UNSIGNED_BYTE,
  image,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_sRGB)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_sRGB)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md)
- [WebGLRenderingContext.texSubImage2D()](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md)
- [WebGLRenderingContext.renderbufferStorage()](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md)
- [WebGLRenderingContext.getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md)
