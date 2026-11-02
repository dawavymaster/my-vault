---
title: 'MDN — WebGLRenderingContext: texSubImage2D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/texSubImage2D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f29238b6532e3ccd699276b7e0be09e9186081ce489b19fd37ecf8e2c85f63ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 461
---

# MDN — WebGLRenderingContext: texSubImage2D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EXT_sRGB extension](Web-API-EXT_sRGB--e3abd87383.md) · [EXT_texture_norm16 extension](Web-API-EXT_texture_norm16--81083ea721.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [ImageData](Web-API-ImageData--97303801ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/texSubImage2D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/texsubimage2d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/texsubimage2d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.texSubImage2D`

## Reference text

*[worker availability: see upstream page]*

The **`texSubImage2D()`** method of the [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) interface of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specifies a two-dimensional sub-rectangle for a texture image.

## Syntax

```js-nolint
// WebGL 1:
texSubImage2D(target, level, xoffset, yoffset, width, height, format, type, srcData)
texSubImage2D(target, level, xoffset, yoffset, format, type, source)

// Additionally available in WebGL 2:
texSubImage2D(target, level, xoffset, yoffset, width, height, format, type, srcData, srcOffset)
texSubImage2D(target, level, xoffset, yoffset, width, height, format, type, source)
texSubImage2D(target, level, xoffset, yoffset, width, height, format, type, offset)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) of the active texture. Possible values:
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
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the lower left texel x coordinate of a width-wide by height-wide rectangular subregion of the texture array.
- `yoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the lower left texel y coordinate of a width-wide by height-wide rectangular subregion of the texture array.
- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the texture in texels.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the texture in texels.
- `format`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying how each integer element in the raw texel data should be interpreted as color components. Possible values:
    - `gl.ALPHA`: Discards the red, green and blue components and reads the alpha component.
    - `gl.RGB`: Discards the alpha components and reads the red, green and blue components.
    - `gl.RGBA`: Red, green, blue and alpha components are read from the color buffer.
    - `gl.LUMINANCE`: Each color component is a luminance component, alpha is 1.0.
    - `gl.LUMINANCE_ALPHA`: Each component is a luminance/alpha component.

    When using the [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md) extension:
    - `ext.SRGB_EXT`
    - `ext.SRGB_ALPHA_EXT`

    When using a [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md), the following values are available additionally:
    - `gl.RED`
    - `gl.RED_INTEGER`
    - `gl.RG`
    - `gl.RG_INTEGER`
    - `gl.RGB_INTEGER`
    - `gl.RGBA_INTEGER`
    - `gl.DEPTH_COMPONENT`
    - `gl.DEPTH_STENCIL`

- `type`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the size of each integer element in the raw texel data. For the combinations of `format` and `type` available, see [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md).

The texture source can be provided in one of three ways: from an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) (possibly shared) using `srcData` and `srcOffset`; from a DOM pixel `source`; or, in WebGL 2, from `gl.PIXEL_UNPACK_BUFFER` using `offset`.

- `srcData`
  - : A [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) containing the compressed texture data. Its type must match the `type` parameter; see [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md).
- `srcOffset` *[optional]*
  - : (WebGL 2 only) An integer specifying the index of `srcData` to start reading from. Defaults to `0`.
- `source`
  - : Read from a DOM pixel source, which can be one of:
    - [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
    - [ImageData](Web-API-ImageData--97303801ed.md)
    - [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md)
    - [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
    - [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)
    - [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
    - [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)

    In WebGL 1, the `width` and `height` are always inferred from the source. In WebGL 2, they can also be explicitly specified.

- `offset`
  - : (WebGL 2 only) A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying the starting address in the buffer bound to `gl.PIXEL_UNPACK_BUFFER`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, gl.RGBA, gl.UNSIGNED_BYTE, image);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/texSubImage2D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/texSubImage2D)

## See also

- [WebGLRenderingContext.createTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createTexture)
- [WebGLRenderingContext.bindTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindTexture)
- [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md)
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
- [WebGLRenderingContext.copyTexImage2D()](Web-API-WebGLRenderingContext-copyTexImage2D--bfb982a7ea.md)
- [WebGLRenderingContext.getTexParameter()](Web-API-WebGLRenderingContext-getTexParameter--812532e4f3.md)
- [OES_texture_float](Web-API-OES_texture_float--e7f0849fe7.md)
- [OES_texture_half_float](Web-API-OES_texture_half_float--b5cf946a44.md)
- [EXT_sRGB](Web-API-EXT_sRGB--e3abd87383.md)
- [EXT_texture_norm16](Web-API-EXT_texture_norm16--81083ea721.md)
