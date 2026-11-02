---
title: 'MDN — WebGL2RenderingContext: framebufferTextureLayer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/framebufferTextureLayer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e22b60eab84c334ac644ba1f587f9683f8f276262ca10b479eafb93e97178ffe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — WebGL2RenderingContext: framebufferTextureLayer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: framebufferTexture2D() method](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md) · [WebGLTexture](Web-API-WebGLTexture--92701306de.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/framebufferTextureLayer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/framebuffertexturelayer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/framebuffertexturelayer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.framebufferTextureLayer`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.framebufferTextureLayer()`**
method of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) attaches a single
layer of a texture to a framebuffer.

This method is similar to [WebGLRenderingContext.framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md),
but only a given single layer of the texture level is attached to the attachment point.

## Syntax

```js-nolint
framebufferTextureLayer(target, attachment, texture, level, layer)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target). Possible values:
    - `gl.FRAMEBUFFER`: Collection buffer data storage of color, alpha,
      depth and stencil buffers used to render an image.
    - `gl.DRAW_FRAMEBUFFER`: Equivalent to `gl.FRAMEBUFFER`.
    - `gl.READ_FRAMEBUFFER`: Used as a source for reading operations.

- `attachment`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the attachment point for the
    `texture`. Possible values:
    - `gl.COLOR_ATTACHMENT{0-15}`: Attaches the texture to one of the
      framebuffer's color buffers.
    - `gl.DEPTH_ATTACHMENT`: Attaches the texture to the framebuffer's
      depth buffer.
    - `gl.STENCIL_ATTACHMENT`: Attaches the texture to the framebuffer's
      stencil buffer.
    - `gl.DEPTH_STENCIL_ATTACHMENT`: depth and stencil buffer.

- `texture`
  - : A [WebGLTexture](Web-API-WebGLTexture--92701306de.md) object whose image to attach.
- `level`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the mipmap level of the texture image to attach.
- `layer`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the layer of the texture image to attach.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.framebufferTextureLayer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, texture, 0, 8);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/framebufferTextureLayer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/framebufferTextureLayer)

## See also

- [WebGLRenderingContext.framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md)
