---
title: 'MDN — WebGL2RenderingContext: texStorage2D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texStorage2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 27b257d07a04e0d685c54737a479663126ab5affbf666baf9a55379fa6757bf3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 299
---

# MDN — WebGL2RenderingContext: texStorage2D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WEBGL_compressed_texture_etc extension](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: texImage2D() method](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texStorage2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/texstorage2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/texstorage2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.texStorage2D`

## Reference text

*[worker availability: see upstream page]*

The **`texStorage2D()`** method of the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies all levels of two-dimensional texture storage.

## Syntax

```js-nolint
texStorage2D(target, levels, internalformat, width, height)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) of the active texture. Possible values:
    - `gl.TEXTURE_2D`: A two-dimensional texture.
    - `gl.TEXTURE_CUBE_MAP`: A cube-mapped texture.
- `levels`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of texture levels.
- `internalformat`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the texture store format. Possible values:
    - `gl.R8`
    - `gl.R8_SNORM`
    - `gl.R16F`
    - `gl.R32F`
    - `gl.R8UI`
    - `gl.R8I`
    - `gl.R16UI`
    - `gl.R16I`
    - `gl.R32UI`
    - `gl.R32I`
    - `gl.RG8`
    - `gl.RG8_SNORM`
    - `gl.RG16F`
    - `gl.RG32F`
    - `gl.RG8UI`
    - `gl.RG8I`
    - `gl.RG16UI`
    - `gl.RG16I`
    - `gl.RG32UI`
    - `gl.RG32I`
    - `gl.RGB8`
    - `gl.SRGB8`
    - `gl.RGB565`
    - `gl.RGB8_SNORM`
    - `gl.R11F_G11F_B10F`
    - `gl.RGB9_E5`
    - `gl.RGB16F`
    - `gl.RGB32F`
    - `gl.RGB8UI`
    - `gl.RGB8I`
    - `gl.RGB16UI`
    - `gl.RGB16I`
    - `gl.RGB32UI`
    - `gl.RGB32I`
    - `gl.RGBA8`
    - `gl.SRGB8_ALPHA8`
    - `gl.RGBA8_SNORM`
    - `gl.RGB5_A1`
    - `gl.RGBA4`
    - `gl.RGB10_A2`
    - `gl.RGBA16F`
    - `gl.RGBA32F`
    - `gl.RGBA8UI`
    - `gl.RGBA8I`
    - `gl.RGB10_A2UI`
    - `gl.RGBA16UI`
    - `gl.RGBA16I`
    - `gl.RGBA32UI`
    - `gl.RGBA32I`
    - `gl.DEPTH_COMPONENT16`
    - `gl.DEPTH_COMPONENT24`
    - `gl.DEPTH_COMPONENT32F`
    - `gl.DEPTH24_STENCIL8`
    - `gl.DEPTH32F_STENCIL8`

    Unlike OpenGL 3.0, WebGL 2 **doesn't support** the following ETC2 and EAC compressed texture formats (see [section 5.37](https://registry.khronos.org/webgl/specs/latest/2.0/#5.37) in the WebGL 2 spec). You might be able to enable them via the [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) extension, though.
    - `gl.COMPRESSED_R11_EAC`
    - `gl.COMPRESSED_SIGNED_R11_EAC`
    - `gl.COMPRESSED_RG11_EAC`
    - `gl.COMPRESSED_SIGNED_RG11_EAC`
    - `gl.COMPRESSED_RGB8_ETC2`
    - `gl.COMPRESSED_SRGB8_ETC2`
    - `gl.COMPRESSED_RGB8_PUNCHTHROUGH_ALPHA1_ETC2`
    - `gl.COMPRESSED_SRGB8_PUNCHTHROUGH_ALPHA1_ETC2`
    - `gl.COMPRESSED_RGBA8_ETC2_EAC`
    - `gl.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC`

    For the description of these formats, see [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md). Because `texStorage2D` does not actually specify a buffer source, the `format` and `type` parameters are irrelevant, and can be considered to be any of the valid values corresponding to the `internalformat`.

- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the texture in texels.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the texture in texels.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGB8, 256, 256);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texStorage2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texStorage2D)

## See also

- [WebGL2RenderingContext.texStorage3D()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texStorage3D)
- [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md)
