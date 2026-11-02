---
title: 'MDN — ANGLE_instanced_arrays: drawArraysInstancedANGLE() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays/drawArraysInstancedANGLE
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c08fbc0e8693c9715a68c2d18c4438eb82da820b34a9807690deb5fe4d0b5912
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — ANGLE_instanced_arrays: drawArraysInstancedANGLE() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays: drawElementsInstancedANGLE() method](Web-API-ANGLE_instanced_arrays-drawElementsInstancedANGLE--c25b053a57.md) · [WEBGL_multi_draw: multiDrawArraysInstancedWEBGL() method](Web-API-WEBGL_multi_draw-multiDrawArraysInstancedWEBGL--ca565faab0.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL2RenderingContext: drawArraysInstanced() method](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md) · [WebGL2RenderingContext: drawElementsInstanced() method](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md) · [WebGLRenderingContext: drawArrays() method](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays/drawArraysInstancedANGLE) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/angle_instanced_arrays/drawarraysinstancedangle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/angle_instanced_arrays/drawarraysinstancedangle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ANGLE_instanced_arrays.drawArraysInstancedANGLE`

## Reference text

The **`ANGLE_instanced_arrays.drawArraysInstancedANGLE()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) renders primitives from array data like the [gl.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md) method. In addition, it can execute multiple instances of the range of elements.

> [!NOTE]
> When using [WebGL2](Web-API-WebGL2RenderingContext--17c46985b8.md), this method is available as [gl.drawArraysInstanced()](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md) by default.

## Syntax

```js-nolint
drawArraysInstancedANGLE(mode, first, count, primcount)
```

### Parameters

- `mode`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the type primitive to render. Possible values are:
    - `gl.POINTS`: Draws a single dot.
    - `gl.LINE_STRIP`: Draws a straight line to the next vertex.
    - `gl.LINE_LOOP`: Draws a straight line to the next vertex, and connects the last vertex back to the first.
    - `gl.LINES`: Draws a line between a pair of vertices.
    - [`gl.TRIANGLE_STRIP`](https://en.wikipedia.org/wiki/Triangle_strip)
    - [`gl.TRIANGLE_FAN`](https://en.wikipedia.org/wiki/Triangle_fan)
    - `gl.TRIANGLES`: Draws a triangle for a group of three vertices.

- `first`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the starting index in the array of vector points.
- `count`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of indices to be rendered.
- `primcount`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of instances of the range of elements to execute.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `mode` is not one of the accepted values, a `gl.INVALID_ENUM` error is thrown.
- If `first`, `count` or `primcount` are negative, a `gl.INVALID_VALUE` error is thrown.
- if `gl.CURRENT_PROGRAM` is [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md), a `gl.INVALID_OPERATION` error is thrown.

## Examples

```js
const ext = gl.getExtension("ANGLE_instanced_arrays");
ext.drawArraysInstancedANGLE(gl.POINTS, 0, 8, 4);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays/drawArraysInstancedANGLE)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays/drawArraysInstancedANGLE)

## See also

- [ext.drawElementsInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawElementsInstancedANGLE--c25b053a57.md)
- [ext.vertexAttribDivisorANGLE()](https://developer.mozilla.org/en-US/docs/Web/API/ANGLE_instanced_arrays/vertexAttribDivisorANGLE)
- [WebGLRenderingContext.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)
- [WebGLRenderingContext.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)
- [WebGL2RenderingContext.drawArraysInstanced()](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md)
- [WebGL2RenderingContext.drawElementsInstanced()](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md)
- [WebGL2RenderingContext.vertexAttribDivisor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribDivisor)
- [WEBGL_multi_draw.multiDrawArraysInstancedWEBGL()](Web-API-WEBGL_multi_draw-multiDrawArraysInstancedWEBGL--ca565faab0.md)
