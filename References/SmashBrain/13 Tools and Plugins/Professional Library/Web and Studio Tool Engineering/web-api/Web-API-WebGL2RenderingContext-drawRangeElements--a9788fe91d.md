---
title: 'MDN — WebGL2RenderingContext: drawRangeElements() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawRangeElements
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8b2e92cfa575c23086a03bf6892940f75fe4778711f04e6f4f0e3d9e6b96fed3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 224
---

# MDN — WebGL2RenderingContext: drawRangeElements() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: drawElements() method](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawRangeElements) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/drawrangeelements/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/drawrangeelements/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.drawRangeElements`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.drawRangeElements()`** method of
the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) renders primitives from array
data in a given range.

## Syntax

```js-nolint
drawRangeElements(mode, start, end, count, type, offset)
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

- `start`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the minimum array index contained in
    `offset`.
- `end`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the maximum array index contained in
    `offset`.
- `count`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of elements to be rendered.
- `type`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the type of the values in the element array
    buffer. Possible values are:
    - `gl.UNSIGNED_BYTE`
    - `gl.UNSIGNED_SHORT`
    - `gl.UNSIGNED_INT`

- `offset`
  - : A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying an offset in the element array buffer. Must be
    a valid multiple of the size of the given `type`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `mode` is not one of the accepted values, a
  `gl.INVALID_ENUM` error is thrown.
- If `offset` is a valid multiple of the size of the given type, a
  `gl.INVALID_OPERATION` error is thrown.
- If `count` is negative, a `gl.INVALID_VALUE` error is thrown.

## Examples

```js
gl.drawRangeElements(gl.POINTS, 0, 7, 8, gl.UNSIGNED_BYTE, 0);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawRangeElements)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawRangeElements)

## See also

- [WebGLRenderingContext.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)
