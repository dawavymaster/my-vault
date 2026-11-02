---
title: MDN — WebGLTexture
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLTexture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ecdde81e794eafad2975d552dcaf3c5febd77f9a8d8cc0e612e6e9c4fadb2bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 275
---

# MDN — WebGLTexture

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext: texStorage2D() method](Web-API-WebGL2RenderingContext-texStorage2D--861c9bcee7.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: compressedTexImage2D() method](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md) · [WebGLRenderingContext: compressedTexSubImage2D() method](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md) · [WebGLRenderingContext: copyTexImage2D() method](Web-API-WebGLRenderingContext-copyTexImage2D--bfb982a7ea.md) · [WebGLRenderingContext: copyTexSubImage2D() method](Web-API-WebGLRenderingContext-copyTexSubImage2D--e7ffcbb5a7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTexture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgltexture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgltexture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebGLTexture`

## Reference text

*[worker availability: see upstream page]*

The **WebGLTexture** interface is part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) and represents an opaque texture object providing storage and state for texturing operations.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTexture)

## WebGL textures

The `WebGLTexture` object does not define any methods or properties of its own and its content is not directly accessible. When working with `WebGLTexture` objects, the following methods of the [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) are useful:

- [WebGLRenderingContext.bindTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindTexture)
- [WebGLRenderingContext.createTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createTexture)
- [WebGLRenderingContext.deleteTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteTexture)
- [WebGLRenderingContext.isTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isTexture)

See also the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md) on [Using textures in WebGL](Web-API-WebGL_API-Tutorial-Using_textures_in_WebGL--a6f8bdd733.md).

## WebXR opaque textures

When using [WebXR](Web-API-WebXR_Device_API--c6e2cceb99.md) layers, the [XRWebGLBinding](Web-API-XRWebGLBinding--8fe3ab6459.md) object will return instances of an _opaque_ `WebGLTexture` for the color and depth/stencil attachments.

WebXR methods that return _opaque_ `WebGLTexture` objects:

- [XRWebGLBinding.getSubImage()](Web-API-XRWebGLBinding-getSubImage--9f533417b1.md)
- [XRWebGLBinding.getViewSubImage()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getViewSubImage)

The WebXR _opaque texture_ is identical to the standard `WebGLTexture` with the following exceptions:

- A WebXR opaque texture is invalid outside a WebXR [`requestAnimationFrame()` callback](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) for its session.
- A WebXR opaque texture is invalid until it is returned by [XRWebGLBinding.getSubImage()](Web-API-XRWebGLBinding-getSubImage--9f533417b1.md) or [XRWebGLBinding.getViewSubImage()](https://developer.mozilla.org/en-US/docs/Web/API/XRWebGLBinding/getViewSubImage).
- A WebXR opaque texture for the color attachment contains colors with premultiplied alpha.
- At the end of a [`requestAnimationFrame()` callback](Web-API-XRSession-requestAnimationFrame--b1b1d20610.md) a WebXR opaque texture is unbounded and detached from all [WebGLShader](https://developer.mozilla.org/en-US/docs/Web/API/WebGLShader) objects.
- A WebXR opaque texture behaves as though it was allocated with [texStorage2D](Web-API-WebGL2RenderingContext-texStorage2D--861c9bcee7.md) or [texStorage3D](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texStorage3D), as appropriate, even when using a WebGL 1.0 context.
- If a WebXR opaque texture calls [WebGLRenderingContext.deleteTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteTexture), an `INVALID_OPERATION` error is thrown.
- Changes to the dimension or format of a WebXR opaque texture are not allowed. GL functions may only alter the texel values and texture parameters.

## Examples

### Creating a texture

```js
const canvas = document.getElementById("canvas");
const gl = canvas.getContext("webgl");
const texture = gl.createTexture();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTexture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTexture)

## See also

- [WebGLRenderingContext.bindTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindTexture)
- [WebGLRenderingContext.createTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createTexture)
- [WebGLRenderingContext.deleteTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteTexture)
- [WebGLRenderingContext.isTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isTexture)
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
- [WebGLRenderingContext.compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md)
- [WebGLRenderingContext.copyTexImage2D()](Web-API-WebGLRenderingContext-copyTexImage2D--bfb982a7ea.md)
- [WebGLRenderingContext.copyTexSubImage2D()](Web-API-WebGLRenderingContext-copyTexSubImage2D--e7ffcbb5a7.md)
- [WebGLRenderingContext.generateMipmap()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/generateMipmap)
- [WebGLRenderingContext.getTexParameter()](Web-API-WebGLRenderingContext-getTexParameter--812532e4f3.md)
- [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md)
- [WebGLRenderingContext.texSubImage2D()](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md)
- [WebGLRenderingContext.texParameterf()](Web-API-WebGLRenderingContext-texParameter--140c6a5dec.md)
- [WebGLRenderingContext.texParameteri()](Web-API-WebGLRenderingContext-texParameter--140c6a5dec.md)
