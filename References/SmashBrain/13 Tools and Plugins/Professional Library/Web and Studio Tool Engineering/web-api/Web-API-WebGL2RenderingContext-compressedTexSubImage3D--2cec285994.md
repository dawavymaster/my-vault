---
title: 'MDN — WebGL2RenderingContext: compressedTexSubImage3D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/compressedTexSubImage3D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 151be849f474d151ecf60b53163aded07dfe99af816a45dedd3b422644a2c627
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — WebGL2RenderingContext: compressedTexSubImage3D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_texture_compression_bptc extension](Web-API-EXT_texture_compression_bptc--f493d191f2.md) · [EXT_texture_compression_rgtc extension](Web-API-EXT_texture_compression_rgtc--a594aff742.md) · [WEBGL_compressed_texture_astc extension](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) · [WEBGL_compressed_texture_etc extension](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) · [WEBGL_compressed_texture_pvrtc extension](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md) · [WEBGL_compressed_texture_s3tc extension](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/compressedTexSubImage3D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/compressedtexsubimage3d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/compressedtexsubimage3d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.compressedTexSubImage3D`

## Reference text

*[worker availability: see upstream page]*

The **`compressedTexSubImage3D()`** method of the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) interface of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies a three-dimensional sub-rectangle for a texture image in a compressed format.

Compressed image formats are only available via some [WebGL extension](Web-API-WebGL_API-Using_Extensions--eaec06b076.md).

## Syntax

```js-nolint
compressedTexSubImage3D(target, level, xoffset, yoffset, zoffset, width, height, depth, format, imageSize, offset)

compressedTexSubImage3D(target, level, xoffset, yoffset, zoffset, width, height, depth, format, srcData)
compressedTexSubImage3D(target, level, xoffset, yoffset, zoffset, width, height, depth, format, srcData, srcOffset)
compressedTexSubImage3D(target, level, xoffset, yoffset, zoffset, width, height, depth, format, srcData, srcOffset, srcLengthOverride)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) of the active compressed texture. Possible values:
    - `gl.TEXTURE_3D`: A three-dimensional texture.
    - `gl.TEXTURE_2D_ARRAY`: A two-dimensional array texture.
- `level`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the level of detail. Level 0 is the base image level and level _n_ is the n-th mipmap reduction level.
- `xoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the x offset within the compressed texture image.
- `yoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the y offset within the compressed texture image.
- `zoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the z offset within the compressed texture image.
- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the compressed texture in texels.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the compressed texture in texels.
- `depth`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the depth of the texture/the number of textures in a `TEXTURE_2D_ARRAY`.
- `format`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the compressed image format. For a list of possible values, see [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md).

The texture source can be provided in one of two ways: from an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) (possibly shared) using `srcData`, `srcOffset`, and `srcLengthOverride`; or, in WebGL 2, from `gl.PIXEL_UNPACK_BUFFER` using `imageSize` and `offset`.

- `srcData`
  - : A [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the compressed texture data.
- `srcOffset` *[optional]*
  - : An integer specifying the index of `srcData` to start reading from. Defaults to `0`.
- `srcLengthOverride` *[optional]*
  - : An integer specifying the number of elements in `srcData` to read. Defaults to `srcData.length - srcOffset`.
- `imageSize`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the size of the image data in bytes.
- `offset`
  - : A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying the starting address in the buffer bound to `gl.PIXEL_UNPACK_BUFFER`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.compressedTexSubImage3D(
  gl.TEXTURE_3D,
  0,
  0,
  0,
  512,
  512,
  512,
  gl.COMPRESSED_R11_EAC,
  textureData,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/compressedTexSubImage3D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/compressedTexSubImage3D)

## See also

- [Using WebGL extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md)
- [WebGL2RenderingContext.compressedTexImage3D()](Web-API-WebGL2RenderingContext-compressedTexImage3D--0983fd7676.md)
- [WEBGL_compressed_texture_s3tc](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md)
- [WEBGL_compressed_texture_s3tc_srgb](Web-API-WEBGL_compressed_texture_s3tc_srgb--49c2ad8f62.md)
- [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md)
- [WEBGL_compressed_texture_pvrtc](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md)
- [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md)
- [EXT_texture_compression_bptc](Web-API-EXT_texture_compression_bptc--f493d191f2.md)
- [EXT_texture_compression_rgtc](Web-API-EXT_texture_compression_rgtc--a594aff742.md)
