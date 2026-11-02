---
title: MDN — WEBGL_depth_texture extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_depth_texture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b6f80edfd9eeda11e231598afa98e62d2aa1ed65b77c12d998cf02cc169f5d4e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 156
---

# MDN — WEBGL_depth_texture extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: framebufferTexture2D() method](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md) · [WebGLRenderingContext: texImage2D() method](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_depth_texture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_depth_texture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_depth_texture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.WEBGL_depth_texture`

## Reference text

The **`WEBGL_depth_texture`** extension is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and defines 2D depth and depth-stencil textures.

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method. For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md) in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

> [!NOTE]
> This extension is only available to [WebGL1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) contexts. In [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md), the functionality of this extension is available on the WebGL2 context by default. The constant in WebGL2 is `gl.UNSIGNED_INT_24_8`.

## Constants

This extension adds a new constant:

- `ext.UNSIGNED_INT_24_8_WEBGL`
  - : Unsigned integer type for 24-bit depth texture data.

## Extended methods

This extension extends [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md):

- The `format` and `internalformat` parameters now accept `gl.DEPTH_COMPONENT` and `gl.DEPTH_STENCIL`.
- The `type` parameter now accepts `gl.UNSIGNED_SHORT`, `gl.UNSIGNED_INT`, and `ext.UNSIGNED_INT_24_8_WEBGL`.
- The `pixels` parameter now accepts a [Uint16Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint16Array--91ed7bd7ae.md) or a [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) object.

This extension extends [WebGLRenderingContext.framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md):

- The `attachment` parameter now accepts `gl.DEPTH_STENCIL_ATTACHMENT`.

## Examples

```js
const ext = gl.getExtension("WEBGL_depth_texture");

gl.texImage2D(
  gl.TEXTURE_2D,
  0,
  gl.DEPTH_COMPONENT,
  512,
  512,
  0,
  gl.DEPTH_COMPONENT,
  gl.UNSIGNED_SHORT,
  null,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_depth_texture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_depth_texture)

## See also

- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md)
- [WebGLRenderingContext.framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md)
