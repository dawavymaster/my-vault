---
title: 'MDN — WebGLRenderingContext: drawElements() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 240bc514a41bfeca5a0c9e7b566a3d7ab9cd63bcc4456bb033c34c9ee25592f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 306
---

# MDN — WebGLRenderingContext: drawElements() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WEBGL_multi_draw: multiDrawElementsWEBGL() method](Web-API-WEBGL_multi_draw-multiDrawElementsWEBGL--3df9d3cb45.md) · [WebGLRenderingContext: drawArrays() method](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/drawelements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/drawelements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.drawElements`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.drawElements()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) renders primitives from array data.

## Syntax

```js-nolint
drawElements(mode, count, type, offset)
```

### Parameters

- `mode`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the type primitive to render. Possible values
    are:
    - `gl.POINTS`: Draws a single dot.
    - `gl.LINE_STRIP`: Draws a straight line to the next vertex.
    - `gl.LINE_LOOP`: Draws a straight line to the next vertex, and
      connects the last vertex back to the first.
    - `gl.LINES`: Draws a line between a pair of vertices.
    - [`gl.TRIANGLE_STRIP`](https://en.wikipedia.org/wiki/Triangle_strip)
    - [`gl.TRIANGLE_FAN`](https://en.wikipedia.org/wiki/Triangle_fan)
    - `gl.TRIANGLES`: Draws a triangle for a group of three vertices.

- `count`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of elements of the bound element array
    buffer to be rendered. For example, to draw a wireframe triangle with `gl.LINES`
    the count should be 2 endpoints per line × 3 lines = 6 elements. However to draw the
    same wireframe triangle with `gl.LINE_STRIP` the element array buffer does not
    repeat the indices for the end of the first line/start of the second line, and end of the
    second line/start of the third line, so `count` will be four. To draw the same
    triangle with `gl.LINE_LOOP` the element array buffer does not repeat the
    first/last vertex either so `count` will be three.
- `type`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the type of the values in the element array
    buffer. Possible values are:
    - `gl.UNSIGNED_BYTE`
    - `gl.UNSIGNED_SHORT`

    When using the [OES_element_index_uint](https://developer.mozilla.org/en-US/docs/Web/API/OES_element_index_uint) extension:
    - `gl.UNSIGNED_INT`

- `offset`
  - : A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying a byte offset in the element array buffer. Must
    be a valid multiple of the size of the given `type`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `mode` is not one of the accepted values, a
  `gl.INVALID_ENUM` error is thrown.
- If `offset` is not a valid multiple of the size of the given type, a
  `gl.INVALID_OPERATION` error is thrown.
- If `count` is negative, a `gl.INVALID_VALUE` error is thrown.

## Examples

```js
gl.drawElements(gl.POINTS, 8, gl.UNSIGNED_BYTE, 0);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawElements)

## See also

- [WebGLRenderingContext.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)
- [OES_element_index_uint](https://developer.mozilla.org/en-US/docs/Web/API/OES_element_index_uint)
- [WEBGL_multi_draw.multiDrawElementsWEBGL()](Web-API-WEBGL_multi_draw-multiDrawElementsWEBGL--3df9d3cb45.md)
