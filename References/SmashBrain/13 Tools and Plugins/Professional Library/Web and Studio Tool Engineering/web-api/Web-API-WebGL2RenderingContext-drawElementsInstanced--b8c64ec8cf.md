---
title: 'MDN — WebGL2RenderingContext: drawElementsInstanced() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawElementsInstanced
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34175efad46e8b537e7e8abdf728075c0d49a77279eb0bf181c5753cae10a418
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — WebGL2RenderingContext: drawElementsInstanced() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) · [ANGLE_instanced_arrays: drawArraysInstancedANGLE() method](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md) · [WEBGL_multi_draw: multiDrawElementsInstancedWEBGL() method](Web-API-WEBGL_multi_draw-multiDrawElementsInstancedWEBGL--c1bbc3ee2f.md) · [WebGL2RenderingContext: drawArraysInstanced() method](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: drawArrays() method](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawElementsInstanced) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/drawelementsinstanced/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/drawelementsinstanced/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.drawElementsInstanced`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.drawElementsInstanced()`** method
of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) renders primitives from
array data like the [gl.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md) method. In addition, it can execute multiple instances of a set
of elements.

> [!NOTE]
> When using [WebGL 1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md), the [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) extension can provide this method,
> too.

## Syntax

```js-nolint
drawElementsInstanced(mode, count, type, offset, instanceCount)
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
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of elements to be rendered.
- `type`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the type of the values in the element array
    buffer. Possible values are:
    - `gl.UNSIGNED_BYTE`
    - `gl.UNSIGNED_SHORT`
    - `gl.UNSIGNED_INT` When using the [OES_element_index_uint](https://developer.mozilla.org/en-US/docs/Web/API/OES_element_index_uint) extension.

- `offset`
  - : A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying an offset in the element array buffer. Must be
    a valid multiple of the size of the given `type`.
- `instanceCount`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of instances of the set of elements
    to execute.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `mode` is not one of the accepted values, a
  `gl.INVALID_ENUM` error is thrown.
- If `offset` is a valid multiple of the size of the given type, a
  `gl.INVALID_OPERATION` error is thrown.
- If `count` or `instanceCount` are negative, a
  `gl.INVALID_VALUE` error is thrown.

## Examples

```js
gl.drawElementsInstanced(gl.POINTS, 2, gl.UNSIGNED_SHORT, 0, 4);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawElementsInstanced)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawElementsInstanced)

## See also

- [ext.drawArraysInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md)
- [ext.vertexAttribDivisorANGLE()](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays/vertexAttribDivisorANGLE)
- [WebGLRenderingContext.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)
- [WebGLRenderingContext.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)
- [WebGL2RenderingContext.drawArraysInstanced()](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md)
- [WebGL2RenderingContext.vertexAttribDivisor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribDivisor)
- [WEBGL_multi_draw.multiDrawElementsInstancedWEBGL()](Web-API-WEBGL_multi_draw-multiDrawElementsInstancedWEBGL--c1bbc3ee2f.md)
