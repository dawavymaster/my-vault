---
title: 'MDN — WebGL2RenderingContext: drawArraysInstanced() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawArraysInstanced
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5ff3c77bdb029935c5b4c85ee2ae8faba9fa8636cbe0959bf82b4ead0a8167fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — WebGL2RenderingContext: drawArraysInstanced() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) · [ANGLE_instanced_arrays: drawArraysInstancedANGLE() method](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md) · [WEBGL_multi_draw: multiDrawArraysInstancedWEBGL() method](Web-API-WEBGL_multi_draw-multiDrawArraysInstancedWEBGL--ca565faab0.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: drawArrays() method](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawArraysInstanced) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/drawarraysinstanced/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/drawarraysinstanced/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.drawArraysInstanced`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.drawArraysInstanced()`** method
of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) renders primitives from
array data like the [gl.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)
method. In addition, it can execute multiple instances of the range of elements.

> [!NOTE]
> When using [WebGL 1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md),
> the [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) extension can provide this method,
> too.

## Syntax

```js-nolint
drawArraysInstanced(mode, first, count, instanceCount)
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

- `first`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the starting index in the array of vector points.
- `count`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of indices to be rendered.
- `instanceCount`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of instances of the range of elements
    to execute.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
gl.drawArraysInstanced(gl.POINTS, 0, 8, 4);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawArraysInstanced)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawArraysInstanced)

## See also

- [ANGLE_instanced_arrays.drawArraysInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md)
- [WEBGL_multi_draw.multiDrawArraysInstancedWEBGL()](Web-API-WEBGL_multi_draw-multiDrawArraysInstancedWEBGL--ca565faab0.md)
