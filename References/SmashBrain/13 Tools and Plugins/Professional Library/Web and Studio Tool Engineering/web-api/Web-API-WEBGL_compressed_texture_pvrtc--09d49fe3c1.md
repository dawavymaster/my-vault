---
title: MDN — WEBGL_compressed_texture_pvrtc extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_pvrtc
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ca188a1a3eabb183324205ea34fa27af4ba23ab6a68259c2ec8e3f7c242a110
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — WEBGL_compressed_texture_pvrtc extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: compressedTexImage2D() method](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) · [WebGLRenderingContext: compressedTexSubImage2D() method](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_pvrtc) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_compressed_texture_pvrtc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_compressed_texture_pvrtc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.WEBGL_compressed_texture_pvrtc`

## Reference text

The **`WEBGL_compressed_texture_pvrtc`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and exposes four [PVRTC compressed texture formats](https://en.wikipedia.org/wiki/PVRTC).

Compressed textures reduce the amount of memory needed to store a texture on the GPU, allowing for higher resolution textures or more of the same resolution textures.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> PVRTC is typically only available on mobile devices with PowerVR chipsets.
> It is used in all generations of the iPhone, iPod Touch and iPad and supported on certain Android devices that use a PowerVR GPU.
>
> This extension is available to both, [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts.

> [!NOTE]
> On iOS devices, this extension is named `WEBKIT_WEBGL_compressed_texture_pvrtc`.

## Constants

The compressed texture formats are exposed by four constants and can be used in two functions: [compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) (where the `height` and `width` parameters must be powers of 2) and [compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md) (where the height and width parameters must equal the current values of the existing texture and the `xoffset` and `yoffset` parameters must be 0).

- `ext.COMPRESSED_RGB_PVRTC_4BPPV1_IMG`
  - : RGB compression in 4-bit mode. One block for each 4×4 pixels.
- `ext.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG`
  - : RGBA compression in 4-bit mode. One block for each 4×4 pixels.
- `ext.COMPRESSED_RGB_PVRTC_2BPPV1_IMG`
  - : RGB compression in 2-bit mode. One block for each 8×4 pixels.
- `ext.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG`
  - : RGBA compression in 2-bit mode. One block for each 8×4 pixels.

## Examples

```js
const ext = gl.getExtension("WEBGL_compressed_texture_pvrtc");

const texture = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, texture);

gl.compressedTexImage2D(
  gl.TEXTURE_2D,
  0,
  ext.COMPRESSED_RGB_PVRTC_4BPPV1_IMG,
  512,
  512,
  0,
  textureData,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_pvrtc)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_pvrtc)

## See also

- [PVRTC Texture Compression – Wikipedia](https://en.wikipedia.org/wiki/PVRTC)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
- [WebGLRenderingContext.compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md)
- [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)
