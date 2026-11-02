---
title: 'MDN — WebGL2RenderingContext: texImage3D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texImage3D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b98f6e5595d8d6c35e9f03115c1c8c58f2ba35e30307b599dae5b6d50ed5988b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — WebGL2RenderingContext: texImage3D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md) · [EXT_texture_norm16 extension](Web-API-EXT_texture_norm16--81083ea721.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [ImageData](Web-API-ImageData--97303801ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texImage3D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/teximage3d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/teximage3d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.texImage3D`

## Reference text

*[worker availability: see upstream page]*

The **`texImage3D()`** method of the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) interface of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies a three-dimensional texture image.

## Syntax

```js-nolint
texImage3D(target, level, internalformat, width, height, depth, border, format, type, srcData)
texImage3D(target, level, internalformat, width, height, depth, border, format, type, srcData, srcOffset)
texImage3D(target, level, internalformat, width, height, depth, border, format, type, source)
texImage3D(target, level, internalformat, width, height, depth, border, format, type, offset)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) of the active texture. Possible values:
    - `gl.TEXTURE_3D`: A three-dimensional texture.
    - `gl.TEXTURE_2D_ARRAY`: A two-dimensional array texture.
- `level`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the level of detail. Level 0 is the base image level and level _n_ is the n-th mipmap reduction level.
- `internalformat`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying how the texture should be stored after it's loaded.
- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the texture in texels.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the texture in texels.
- `depth`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the depth of the texture/the number of textures in a `TEXTURE_2D_ARRAY`.
- `border`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the border. Must be 0.
- `format`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying how each integer element in the raw texel data should be interpreted as color components.
- `type`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the size of each integer element in the raw texel data.

    The `internalformat`, `format`, and `type` values must be compatible with each other. For all valid combinations, see [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md).

The texture source can be provided in one of three ways: from an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) (possibly shared) using `srcData` and `srcOffset`; from a DOM pixel `source`; or from `gl.PIXEL_UNPACK_BUFFER` using `offset`.

- `srcData`
  - : A [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the compressed texture data. Its type must match the `type` parameter; see [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md). When `type` is `FLOAT_32_UNSIGNED_INT_24_8_REV`, `srcData` must be `null`.
- `srcOffset` *[optional]*
  - : An integer specifying the index of `srcData` to start reading from. Defaults to `0`.
- `source`
  - : Read from a DOM pixel source, which can be one of:
    - [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
    - [ImageData](Web-API-ImageData--97303801ed.md)
    - [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md)
    - [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
    - [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)
    - [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
    - [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)
- `offset`
  - : A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying the starting address in the buffer bound to `gl.PIXEL_UNPACK_BUFFER`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.texImage3D(
  gl.TEXTURE_3D,
  0, // level
  gl.RGBA, // internalFormat
  1, // width
  1, // height
  1, // depth
  0, // border
  gl.RGBA, // format
  gl.UNSIGNED_BYTE, // type
  new Uint8Array([0xff, 0x00, 0x00, 0x00]),
); // data
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texImage3D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texImage3D)

## See also

- [WebGLRenderingContext.createTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createTexture)
- [WebGLRenderingContext.bindTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindTexture)
- [WebGL2RenderingContext.texSubImage3D()](Web-API-WebGL2RenderingContext-texSubImage3D--eff92a1477.md)
- [WebGL2RenderingContext.compressedTexImage3D()](Web-API-WebGL2RenderingContext-compressedTexImage3D--0983fd7676.md)
- [WebGL2RenderingContext.copyTexSubImage3D()](Web-API-WebGL2RenderingContext-copyTexSubImage3D--715b0d082c.md)
- [WebGLRenderingContext.getTexParameter()](Web-API-WebGLRenderingContext-getTexParameter--812532e4f3.md)
- [WEBGL_depth_texture](Web-API-WEBGL_depth_texture--046c3f3611.md)
- [OES_texture_float](Web-API-OES_texture_float--e7f0849fe7.md)
- [OES_texture_half_float](Web-API-OES_texture_half_float--b5cf946a44.md)
- [EXT_texture_norm16](Web-API-EXT_texture_norm16--81083ea721.md)
- [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md)
