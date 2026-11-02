---
title: 'MDN — WebGLRenderingContext: bindFramebuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindFramebuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 18a422e16fac44818eb0252b8f009b08ad29985c857bcf9c0cb54f136c3247fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — WebGLRenderingContext: bindFramebuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindFramebuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/bindframebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/bindframebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.bindFramebuffer`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.bindFramebuffer()`** method of the
[WebGL API](Web-API-WebGL_API--9deccaa3de.md) binds to the specified target the provided [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer), or, if the `framebuffer` argument is null, the default [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer), which is associated with the canvas rendering context.

## Syntax

```js-nolint
bindFramebuffer(target, framebuffer)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target). Possible values:
    - `gl.FRAMEBUFFER`
      - : Collection buffer data storage of color, alpha,
        depth and stencil buffers used as both a destination for drawing and as a source for reading (see below).

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.DRAW_FRAMEBUFFER`
      - : Used as a destination for drawing operations such as `gl.draw*`, `gl.clear*` and `gl.blitFramebuffer`.
    - `gl.READ_FRAMEBUFFER`
      - : Used as a source for reading operations such as `gl.readPixels` and `gl.blitFramebuffer`.

- `framebuffer`
  - : A [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) object to bind, or [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) for binding the [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) or [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md) object associated with the rendering context.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

A `gl.INVALID_ENUM` error is thrown if `target` is not
`gl.FRAMEBUFFER`, `gl.DRAW_FRAMEBUFFER`, or
`gl.READ_FRAMEBUFFER`.

## Examples

### Binding a frame buffer

```js
const canvas = document.getElementById("canvas");
const gl = canvas.getContext("webgl");
const framebuffer = gl.createFramebuffer();

gl.bindFramebuffer(gl.FRAMEBUFFER, framebuffer);
```

### Getting current bindings

To check the current frame buffer binding, query the `FRAMEBUFFER_BINDING`
constant.

```js
gl.getParameter(gl.FRAMEBUFFER_BINDING);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindFramebuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindFramebuffer)

## See also

- [WebGLRenderingContext.createFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createFramebuffer)
- [WebGLRenderingContext.deleteFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteFramebuffer)
- [WebGLRenderingContext.isFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isFramebuffer)
- Other buffers: [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer), [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
