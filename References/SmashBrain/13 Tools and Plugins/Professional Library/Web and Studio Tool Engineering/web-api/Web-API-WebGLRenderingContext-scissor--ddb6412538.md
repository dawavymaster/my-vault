---
title: 'MDN — WebGLRenderingContext: scissor() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/scissor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fa44b485d838d0c78e30082f8ab04243dd17e8ecaa44c1ec96561ae516a0fb3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — WebGLRenderingContext: scissor() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: disable() method](Web-API-WebGLRenderingContext-disable--0318c31da4.md) · [WebGLRenderingContext: enable() method](Web-API-WebGLRenderingContext-enable--ef5a106c43.md) · [WebGLRenderingContext: viewport() method](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/scissor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/scissor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/scissor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.scissor`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.scissor()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) sets a scissor box, which limits
the drawing to a specified rectangle.

## Syntax

```js-nolint
scissor(x, y, width, height)
```

### Parameters

- `x`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the horizontal coordinate for the lower left
    corner of the box. Default value: 0.
- `y`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the vertical coordinate for the lower left corner
    of the box. Default value: 0.
- `width`
  - : A non-negative [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the width of the scissor box.
    Default value: width of the canvas.
- `height`
  - : A non-negative [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the height of the scissor box.
    Default value: height of the canvas.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

If either _width_ or _height_ is a negative value, a
`gl.INVALID_VALUE` error is thrown.

## Examples

When the scissor test is enabled, only pixels within the scissor box can be modified by
drawing commands.

```js
// turn on scissor test
gl.enable(gl.SCISSOR_TEST);

// set the scissor rectangle
gl.scissor(x, y, width, height);

// execute drawing commands in the scissor box (e.g. clear)

// turn off scissor test again
gl.disable(gl.SCISSOR_TEST);
```

To get the current scissor box dimensions, query the `SCISSOR_BOX` constant
which returns an [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md).

```js
gl.scissor(0, 0, 200, 200);
gl.getParameter(gl.SCISSOR_BOX);
// Int32Array[0, 0, 200, 200]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/scissor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/scissor)

## See also

- [WebGLRenderingContext.viewport()](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md)
- [WebGLRenderingContext.enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md)
- [WebGLRenderingContext.disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md)
