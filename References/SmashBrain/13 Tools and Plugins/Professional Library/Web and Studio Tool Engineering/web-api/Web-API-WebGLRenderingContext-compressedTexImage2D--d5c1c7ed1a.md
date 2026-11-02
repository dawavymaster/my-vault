---
title: 'MDN — WebGLRenderingContext: compressedTexImage2D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexImage2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 613e376eb9c796e42beb10365ce39c947d7aba2636bf13f5ea335a4b92a2555f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 523
---

# MDN — WebGLRenderingContext: compressedTexImage2D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_texture_compression_bptc extension](Web-API-EXT_texture_compression_bptc--f493d191f2.md) · [EXT_texture_compression_rgtc extension](Web-API-EXT_texture_compression_rgtc--a594aff742.md) · [WEBGL_compressed_texture_astc extension](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) · [WEBGL_compressed_texture_etc extension](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) · [WEBGL_compressed_texture_pvrtc extension](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md) · [WEBGL_compressed_texture_s3tc extension](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexImage2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/compressedteximage2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/compressedteximage2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.compressedTexImage2D`

## Reference text

*[worker availability: see upstream page]*

The **`compressedTexImage2D()`** method of the [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) interface of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies a two-dimensional texture image in a compressed format.

Compressed image formats are only available via the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) or some [WebGL extension](Web-API-WebGL_API-Using_Extensions--eaec06b076.md).

## Syntax

```js-nolint
// WebGL 1:
compressedTexImage2D(target, level, internalformat, width, height, border, srcData)

// Additionally available in WebGL 2:
compressedTexImage2D(target, level, internalformat, width, height, border, srcData, srcOffset)
compressedTexImage2D(target, level, internalformat, width, height, border, srcData, srcOffset, srcLengthOverride)
compressedTexImage2D(target, level, internalformat, width, height, border, imageSize, offset)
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
- `internalformat`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the compressed image format. Compressed image formats are only available via the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) or some [WebGL extension](Web-API-WebGL_API-Using_Extensions--eaec06b076.md). Possible values:
    - When using [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md):
      - `gl.GL_COMPRESSED_R11_EAC`
      - `gl.GL_COMPRESSED_SIGNED_R11_EAC`
      - `gl.GL_COMPRESSED_RG11_EAC`
      - `gl.GL_COMPRESSED_SIGNED_RG11_EAC`
      - `gl.GL_COMPRESSED_RGB8_ETC2`
      - `gl.GL_COMPRESSED_SRGB8_ETC2`
      - `gl.GL_COMPRESSED_RGB8_PUNCHTHROUGH_ALPHA1_ETC2`
      - `gl.GL_COMPRESSED_SRGB8_PUNCHTHROUGH_ALPHA1_ETC2`
      - `gl.GL_COMPRESSED_RGBA8_ETC2_EAC`
      - `gl.GL_COMPRESSED_SRGB8_ALPHA8_ETC2_EAC`

    - When using the [WEBGL_compressed_texture_s3tc](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md) extension:
      - `ext.COMPRESSED_RGB_S3TC_DXT1_EXT`
      - `ext.COMPRESSED_RGBA_S3TC_DXT1_EXT`
      - `ext.COMPRESSED_RGBA_S3TC_DXT3_EXT`
      - `ext.COMPRESSED_RGBA_S3TC_DXT5_EXT`

    - When using the [WEBGL_compressed_texture_s3tc_srgb](Web-API-WEBGL_compressed_texture_s3tc_srgb--49c2ad8f62.md) extension:
      - `ext.COMPRESSED_SRGB_S3TC_DXT1_EXT`
      - `ext.COMPRESSED_SRGB_ALPHA_S3TC_DXT1_EXT`
      - `ext.COMPRESSED_SRGB_ALPHA_S3TC_DXT3_EXT`
      - `ext.COMPRESSED_SRGB_ALPHA_S3TC_DXT5_EXT`

    - When using the [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md) extension:
      - `ext.COMPRESSED_R11_EAC`
      - `ext.COMPRESSED_SIGNED_R11_EAC`
      - `ext.COMPRESSED_RG11_EAC`
      - `ext.COMPRESSED_SIGNED_RG11_EAC`
      - `ext.COMPRESSED_RGB8_ETC2`
      - `ext.COMPRESSED_RGBA8_ETC2_EAC`
      - `ext.COMPRESSED_SRGB8_ETC2`
      - `ext.COMPRESSED_SRGB8_ALPHA8_ETC2_EAC`
      - `ext.COMPRESSED_RGB8_PUNCHTHROUGH_ALPHA1_ETC2`
      - `ext.COMPRESSED_SRGB8_PUNCHTHROUGH_ALPHA1_ETC2`

    - When using the [WEBGL_compressed_texture_pvrtc](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md) extension:
      - `ext.COMPRESSED_RGB_PVRTC_4BPPV1_IMG`
      - `ext.COMPRESSED_RGBA_PVRTC_4BPPV1_IMG`
      - `ext.COMPRESSED_RGB_PVRTC_2BPPV1_IMG`
      - `ext.COMPRESSED_RGBA_PVRTC_2BPPV1_IMG`

    - When using the [WEBGL_compressed_texture_etc1](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_etc1) extension:
      - `ext.COMPRESSED_RGB_ETC1_WEBGL`

    - When using the [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md) extension:
      - `ext.COMPRESSED_RGBA_ASTC_4x4_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_4x4_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_5x4_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_5x4_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_5x5_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_5x5_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_6x5_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_6x5_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_6x6_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_6x6_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_8x5_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x5_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_8x6_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x6_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_8x8_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_8x8_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_10x5_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x5_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_10x6_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_10x6_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x6_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_10x10_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_10x10_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_12x10_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_12x10_KHR`
      - `ext.COMPRESSED_RGBA_ASTC_12x12_KHR`, `ext.COMPRESSED_SRGB8_ALPHA8_ASTC_12x12_KHR`

    - When using the [EXT_texture_compression_bptc](Web-API-EXT_texture_compression_bptc--f493d191f2.md) extension:
      - `ext.COMPRESSED_RGBA_BPTC_UNORM_EXT`
      - `ext.COMPRESSED_SRGB_ALPHA_BPTC_UNORM_EXT`
      - `ext.COMPRESSED_RGB_BPTC_SIGNED_FLOAT_EXT`
      - `ext.COMPRESSED_RGB_BPTC_UNSIGNED_FLOAT_EXT`

    - When using the [EXT_texture_compression_rgtc](Web-API-EXT_texture_compression_rgtc--a594aff742.md) extension:
      - `ext.COMPRESSED_RED_RGTC1_EXT`
      - `ext.COMPRESSED_SIGNED_RED_RGTC1_EXT`
      - `ext.COMPRESSED_RED_GREEN_RGTC2_EXT`
      - `ext.COMPRESSED_SIGNED_RED_GREEN_RGTC2_EXT`

- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the texture in texels.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the texture in texels.
- `depth`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the depth of the texture/the number of textures in a `TEXTURE_2D_ARRAY`.
- `border`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the border. Must be 0.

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

const texture = gl.createTexture();
gl.bindTexture(gl.TEXTURE_2D, texture);
gl.compressedTexImage2D(
  gl.TEXTURE_2D,
  0,
  ext.COMPRESSED_RGBA_S3TC_DXT5_EXT,
  512,
  512,
  0,
  textureData,
);
gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexImage2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compressedTexImage2D)

## See also

- [Using WebGL extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md)
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
- [WebGLRenderingContext.compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md)
- [WebGL2RenderingContext.compressedTexSubImage3D()](Web-API-WebGL2RenderingContext-compressedTexSubImage3D--2cec285994.md)
- [WebGL2RenderingContext.compressedTexImage3D()](Web-API-WebGL2RenderingContext-compressedTexImage3D--0983fd7676.md)
- [WEBGL_compressed_texture_s3tc](Web-API-WEBGL_compressed_texture_s3tc--333395fdc9.md)
- [WEBGL_compressed_texture_s3tc_srgb](Web-API-WEBGL_compressed_texture_s3tc_srgb--49c2ad8f62.md)
- [WEBGL_compressed_texture_etc](Web-API-WEBGL_compressed_texture_etc--ce7768367d.md)
- [WEBGL_compressed_texture_pvrtc](Web-API-WEBGL_compressed_texture_pvrtc--09d49fe3c1.md)
- [WEBGL_compressed_texture_etc1](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_compressed_texture_etc1)
- [WEBGL_compressed_texture_astc](Web-API-WEBGL_compressed_texture_astc--08c421e864.md)
- [EXT_texture_compression_bptc](Web-API-EXT_texture_compression_bptc--f493d191f2.md)
- [EXT_texture_compression_rgtc](Web-API-EXT_texture_compression_rgtc--a594aff742.md)
