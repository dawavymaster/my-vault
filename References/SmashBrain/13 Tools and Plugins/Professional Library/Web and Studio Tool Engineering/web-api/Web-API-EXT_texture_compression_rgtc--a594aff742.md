---
title: MDN — EXT_texture_compression_rgtc extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_compression_rgtc
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b8e25451a0b2c6e7309d45ab67a3cead884a8fede314852e0ffc93bc86d40ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — EXT_texture_compression_rgtc extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: compressedTexImage2D() method](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) · [WebGLRenderingContext: compressedTexSubImage2D() method](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_compression_rgtc) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_texture_compression_rgtc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/ext_texture_compression_rgtc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.EXT_texture_compression_rgtc`

## Reference text

The `EXT_texture_compression_rgtc` extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and exposes 4 RGTC compressed texture formats. RGTC is a block-based texture compression format suited for unsigned and signed red and red-green textures (**R**ed-**G**reen **T**exture **C**ompression).

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> Support depends on the system's graphics driver. There is no support on Windows.
>
> This extension is available to both, [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts.

## Constants

The compressed texture formats are exposed by 4 constants and can be used in two functions: [compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) and [compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md).

- `ext.COMPRESSED_RED_RGTC1_EXT`
  - : Each 4x4 block of texels consists of 64 bits of unsigned red image data. See also [BC4 unsigned](https://learn.microsoft.com/en-us/windows/win32/direct3d10/d3d10-graphics-programming-guide-resources-block-compression#bc4).
- `ext.COMPRESSED_SIGNED_RED_RGTC1_EXT`
  - : Each 4x4 block of texels consists of 64 bits of signed red image data. See also [BC4 signed](https://learn.microsoft.com/en-us/windows/win32/direct3d10/d3d10-graphics-programming-guide-resources-block-compression#bc4).
- `ext.COMPRESSED_RED_GREEN_RGTC2_EXT`
  - : Each 4x4 block of texels consists of 64 bits of compressed unsigned red image data followed by 64 bits of compressed unsigned green image data. See also [BC5 unsigned](https://learn.microsoft.com/en-us/windows/win32/direct3d10/d3d10-graphics-programming-guide-resources-block-compression#bc5).
- `ext.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT`
  - : Each 4x4 block of texels consists of 64 bits of compressed signed red image data followed by 64 bits of compressed signed green image data. See also [BC5 signed](https://learn.microsoft.com/en-us/windows/win32/direct3d10/d3d10-graphics-programming-guide-resources-block-compression#bc5).

## Examples

```js
const ext = gl.getExtension("EXT_texture_compression_rgtc");

const texture = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, texture);

gl.compressedTexImage2D(
  gl.TEXTURE_2D,
  0,
  ext.COMPRESSED_RED_RGTC1_EXT,
  128,
  128,
  0,
  textureData,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_compression_rgtc)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EXT_texture_compression_rgtc)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
- [WebGLRenderingContext.compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md)
- [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)
