---
title: 'MDN — WEBGL_multi_draw: multiDrawElementsInstancedWEBGL() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw/multiDrawElementsInstancedWEBGL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a02cc908a0a7f5ca2f38d6a83318e5fef394f05ba4d94f6305db2c2393f3ad8b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 422
---

# MDN — WEBGL_multi_draw: multiDrawElementsInstancedWEBGL() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext: drawElementsInstanced() method](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md) · [WebGLRenderingContext: drawElements() method](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw/multiDrawElementsInstancedWEBGL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_multi_draw/multidrawelementsinstancedwebgl/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_multi_draw/multidrawelementsinstancedwebgl/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension-method`
- browser-compat: `api.WEBGL_multi_draw.multiDrawElementsInstancedWEBGL`

## Reference text

The **`WEBGL_multi_draw.multiDrawElementsInstancedWEBGL()`** method of
the
[WebGL API](Web-API-WebGL_API--9deccaa3de.md) renders multiple primitives from
array data. It is
identical to multiple calls to the
[`gl.drawElementsInstanced()`](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md)
method.

## Syntax

```js-nolint
multiDrawElementsInstancedWEBGL(mode,
    countsList, countsOffset,
    type,
    firstsList, firstsOffset,
    instanceCountsList, instanceCountsOffset,
    drawCount)
```

### Parameters

- `mode`
  - : A [`GLenum`](Web-API-WebGL_API-Types--fcae344f99.md)
    specifying the type primitive to render. Possible values are:
    - `gl.POINTS`: Draws a single dot.
    - `gl.LINE_STRIP`: Draws a straight line to the next vertex.
    - `gl.LINE_LOOP`: Draws a straight line to the next vertex, and
      connects the
      last vertex back to the first.
    - `gl.LINES`: Draws a line between a pair of vertices.
    - [`gl.TRIANGLE_STRIP`](https://en.wikipedia.org/wiki/Triangle_strip)
    - [`gl.TRIANGLE_FAN`](https://en.wikipedia.org/wiki/Triangle_fan)
    - `gl.TRIANGLES`: Draws a triangle for a group of three vertices.

- `countsList`
  - : An [`Int32Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)
    or [`Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
    (of [`GLint`](Web-API-WebGL_API-Types--fcae344f99.md))
    specifying a list of numbers of indices to be rendered.
- `countsOffset`
  - : A [`GLUint`](Web-API-WebGL_API-Types--fcae344f99.md)
    defining the starting point into the `countsList` array.
- type
  - : A [`GLenum`](Web-API-WebGL_API-Types--fcae344f99.md) specifying
    the type of the values in the element array buffer. Possible values are:
    - `gl.UNSIGNED_BYTE`
    - `gl.UNSIGNED_SHORT`
    - When using the [`OES_element_index_uint`](https://developer.mozilla.org/en-US/docs/Web/API/OES_element_index_uint)
      extension:
      - `gl.UNSIGNED_INT`

- `offsetsList`
  - : An [`Int32Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)
    or [`Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
    (of [`GLsizei`](Web-API-WebGL_API-Types--fcae344f99.md))
    specifying a list of starting indices for the arrays of vector points.
- `offsetsOffset`
  - : A [`GLuint`](Web-API-WebGL_API-Types--fcae344f99.md)
    defining the starting point into the `offsetsList` array.
- `instanceCountsList`
  - : An [`Int32Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md)
    or [`Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
    (of [`GLsizei`](Web-API-WebGL_API-Types--fcae344f99.md))
    specifying a list of numbers of instances of the range of elements to execute.
- `instanceCountsOffset`
  - : A [`GLuint`](Web-API-WebGL_API-Types--fcae344f99.md)
    defining the starting point into the `instanceCountsList` array.
- `drawCount`
  - : A [`GLsizei`](Web-API-WebGL_API-Types--fcae344f99.md)
    specifying the number of instances of the range of elements to execute.

### Return value

None.

### Exceptions

- If `mode` is not one of the accepted values, a
  `gl.INVALID_ENUM` error is thrown.
- If `drawCount` or items in `countsList`,
  `offsetsList`, or `instanceCountsList` are negative,
  a `gl.INVALID_VALUE` error is thrown.

## Examples

```js
const counts = new Int32Array(/* … */);
const offsets = new Int32Array(/* … */);
const instanceCounts = new Int32Array(/* … */);
ext.multiDrawElementsInstancedWEBGL(
  gl.TRIANGLES,
  counts,
  0,
  gl.UNSIGNED_SHORT,
  offsets,
  0,
  instanceCounts,
  0,
  counts.length,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw/multiDrawElementsInstancedWEBGL)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw/multiDrawElementsInstancedWEBGL)

## See also

- [`WebGLRenderingContext.drawElements()`](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)
- [`WebGL2RenderingContext.drawElementsInstanced()`](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md)
