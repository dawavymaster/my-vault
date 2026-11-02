---
title: 'MDN — WebGLRenderingContext: compressedTexSubImage2D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexSubImage2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17192ee29fb8f4bb69e790ca71dd2c0a07e637ed589852402b1ffd00c637f9d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 335
---

# MDN — WebGLRenderingContext: compressedTexSubImage2D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_texture_compression_bptc extension](Web-API-EXT_texture_compression_bptc--f493d191f2.md) · [EXT_texture_compression_rgtc extension](Web-API-EXT_texture_compression_rgtc--a594aff742.md) · [WEBGL_compressed_texture_astc extension](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) · [WEBGL_compressed_texture_etc extension](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) · [WEBGL_compressed_texture_pvrtc extension](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md) · [WEBGL_compressed_texture_s3tc extension](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexSubImage2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/compressedtexsubimage2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/compressedtexsubimage2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.compressedTexSubImage2D`

## Reference text

*[worker availability: see upstream page]*

The **`compressedTexSubImage2D()`** method of the [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) interface of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies a two-dimensional sub-rectangle for a texture image in a compressed format.

Compressed image formats are only available via the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) or some [WebGL extension](Web-API-WebGL_API-Using_Extensions--eaec06b076.md).

## Syntax

```js-nolint
// WebGL 1:
compressedTexSubImage2D(target, level, xoffset, yoffset, width, height, format, srcData)

// Additionally available in WebGL 2:
compressedTexSubImage2D(target, level, xoffset, yoffset, width, height, format, srcData, srcOffset)
compressedTexSubImage2D(target, level, xoffset, yoffset, width, height, format, srcData, srcOffset, srcLengthOverride)
compressedTexSubImage2D(target, level, xoffset, yoffset, width, height, format, imageSize, offset)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) of the active compressed texture. Possible values:
    - `gl.TEXTURE_2D`: A two-dimensional texture.
    - `gl.TEXTURE_CUBE_MAP_POSITIVE_X`: Positive X face for a cube-mapped texture.
    - `gl.TEXTURE_CUBE_MAP_NEGATIVE_X`: Negative X face for a cube-mapped texture.
    - `gl.TEXTURE_CUBE_MAP_POSITIVE_Y`: Positive Y face for a cube-mapped texture.
    - `gl.TEXTURE_CUBE_MAP_NEGATIVE_Y`: Negative Y face for a cube-mapped texture.
    - `gl.TEXTURE_CUBE_MAP_POSITIVE_Z`: Positive Z face for a cube-mapped texture.
    - `gl.TEXTURE_CUBE_MAP_NEGATIVE_Z`: Negative Z face for a cube-mapped texture.
- `level`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the level of detail. Level 0 is the base image level and level _n_ is the n-th mipmap reduction level.
- `xoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the horizontal offset within the compressed texture image.
- `yoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the vertical offset within the compressed texture image.
- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the compressed texture.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the compressed texture.
- `format`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the compressed image format. For a list of possible values, see [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md).

The texture source can be provided in one of two ways: from an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) (possibly shared) using `srcData`, `srcOffset`, and `srcLengthOverride`; or, in WebGL 2, from `gl.PIXEL_UNPACK_BUFFER` using `imageSize` and `offset`.

- `srcData`
  - : A [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the compressed texture data.
- `srcOffset` *[optional]*
  - : (WebGL 2 only) An integer specifying the index of `srcData` to start reading from. Defaults to `0`.
- `srcLengthOverride` *[optional]*
  - : (WebGL 2 only) An integer specifying the number of elements in `srcData` to read. Defaults to `srcData.length - srcOffset`.
- `imageSize`
  - : (WebGL 2 only) A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the size of the image data in bytes.
- `offset`
  - : (WebGL 2 only) A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying the starting address in the buffer bound to `gl.PIXEL_UNPACK_BUFFER`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
const ext =
  gl.getExtension("WEBGL_compressed_texture_s3tc") ||
  gl.getExtension("MOZ_WEBGL_compressed_texture_s3tc") ||
  gl.getExtension("WEBKIT_WEBGL_compressed_texture_s3tc");
gl.compressedTexSubImage2D(
  gl.TEXTURE_2D,
  0,
  256,
  256,
  512,
  512,
  ext.COMPRESSED_RGBA_S3TC_DXT5_EXT,
  textureData,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexSubImage2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexSubImage2D)

## See also

- [Using WebGL extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
- [WebGL2RenderingContext.compressedTexSubImage3D()](Web-API-WebGL2RenderingContext-compressedTexSubImage3D--2cec285994.md)
- [WebGL2RenderingContext.compressedTexImage3D()](Web-API-WebGL2RenderingContext-compressedTexImage3D--0983fd7676.md)
- [WEBGL_compressed_texture_s3tc](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md)
- [WEBGL_compressed_texture_s3tc_srgb](Web-API-WEBGL_compressed_texture_s3tc_srgb--49c2ad8f62.md)
- [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md)
- [WEBGL_compressed_texture_pvrtc](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md)
- [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md)
- [EXT_texture_compression_bptc](Web-API-EXT_texture_compression_bptc--f493d191f2.md)
- [EXT_texture_compression_rgtc](Web-API-EXT_texture_compression_rgtc--a594aff742.md)
