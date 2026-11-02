---
title: 'MDN — WebGLRenderingContext: viewport() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/viewport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2c8870380131097fefd45694556fb4e67ba5f11bc6235f71cf8e36392d41028d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — WebGLRenderingContext: viewport() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGLRenderingContext: scissor() method](Web-API-WebGLRenderingContext-scissor--ddb6412538.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/viewport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/viewport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/viewport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.viewport`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.viewport()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) sets the viewport, which specifies
the affine transformation of x and y from normalized device coordinates to window
coordinates.

## Syntax

```js-nolint
viewport(x, y, width, height)
```

### Parameters

- `x`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the horizontal coordinate for the lower left
    corner of the viewport origin. Default value: 0.
- `y`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the vertical coordinate for the lower left corner
    of the viewport origin. Default value: 0.
- `width`
  - : A non-negative [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the viewport. Default
    value: width of the canvas.
- `height`
  - : A non-negative [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the viewport. Default
    value: height of the canvas.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

If either _width_ or _height_ is a negative value, a
`gl.INVALID_VALUE` error is thrown.

## Examples

When you first create a WebGL context, the size of the viewport will match the size of
the canvas. However, if you resize the canvas, you will need to tell the WebGL context a
new viewport setting. In this situation, you can use `gl.viewport`.

```js
gl.viewport(0, 0, canvas.width, canvas.height);
```

The viewport width and height are clamped to a range that is implementation dependent.
To get this range, you can use the `MAX_VIEWPORT_DIMS` constant, which
returns an [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md).

```js
gl.getParameter(gl.MAX_VIEWPORT_DIMS);
// e.g. Int32Array[16384, 16384]
```

To get the current viewport, query the `VIEWPORT` constant.

```js
gl.getParameter(gl.VIEWPORT);
// e.g. Int32Array[0, 0, 640, 480]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/viewport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/viewport)

## See also

- [WebGLRenderingContext.scissor()](Web-API-WebGLRenderingContext-scissor--ddb6412538.md)
- [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)
