---
title: 'MDN — WebGL2RenderingContext: copyTexSubImage3D() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyTexSubImage3D
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69d4c0f73a642804a3cbd65e2653a2d4a9b2227e49d9b4f13f62fbf666864df8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — WebGL2RenderingContext: copyTexSubImage3D() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: compressedTexImage2D() method](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) · [WebGLRenderingContext: copyTexImage2D() method](Web-API-WebGLRenderingContext-copyTexImage2D--bfb982a7ea.md) · [WebGLRenderingContext: texImage2D() method](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md) · [WebGLRenderingContext: texSubImage2D() method](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyTexSubImage3D) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/copytexsubimage3d/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/copytexsubimage3d/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.copyTexSubImage3D`

## Reference text

*[worker availability: see upstream page]*

The **`copyTexSubImage3D()`** method of the [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) interface of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) copies pixels from the current [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) into a 3D texture sub-image.

## Syntax

```js-nolint
copyTexSubImage3D(target, level, xoffset, yoffset, zoffset, x, y, width, height)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) of the active texture. Possible values:
    - `gl.TEXTURE_3D`: A three-dimensional texture.
    - `gl.TEXTURE_2D_ARRAY`: A two-dimensional array texture.
- `level`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the level of detail. Level 0 is the base image level and level _n_ is the n-th mipmap reduction level.
- `xoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the x offset within the texture image.
- `yoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the y offset within the texture image.
- `zoffset`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the z offset within the texture image.
- `x`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the x coordinate of the lower left corner where to start copying.
- `y`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the y coordinate of the lower left corner where to start copying.
- `width`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the texture in texels.
- `height`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the texture in texels.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.copyTexSubImage3D(gl.TEXTURE_3D, 0, 0, 0, 0, 0, 0, 16, 16);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyTexSubImage3D)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyTexSubImage3D)

## See also

- [WebGLRenderingContext.copyTexImage2D()](Web-API-WebGLRenderingContext-copyTexImage2D--bfb982a7ea.md)
- [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md)
- [WebGLRenderingContext.texSubImage2D()](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md)
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
