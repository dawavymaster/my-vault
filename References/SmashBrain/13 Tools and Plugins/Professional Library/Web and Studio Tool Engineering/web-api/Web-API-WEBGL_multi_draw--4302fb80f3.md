---
title: MDN — WEBGL_multi_draw extension
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4884d8d65fd7aa4c83740bd7c23d7e2fdb6abc402758e4f5b6b36fff3f91a044
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 422
---

# MDN — WEBGL_multi_draw extension

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) · [ANGLE_instanced_arrays: drawArraysInstancedANGLE() method](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md) · [ANGLE_instanced_arrays: drawElementsInstancedANGLE() method](Web-API-ANGLE_instanced_arrays-drawElementsInstancedANGLE--c25b053a57.md) · [WEBGL_multi_draw: multiDrawArraysInstancedWEBGL() method](Web-API-WEBGL_multi_draw-multiDrawArraysInstancedWEBGL--ca565faab0.md) · [WEBGL_multi_draw: multiDrawArraysWEBGL() method](Web-API-WEBGL_multi_draw-multiDrawArraysWEBGL--09341670fb.md) · [WEBGL_multi_draw: multiDrawElementsInstancedWEBGL() method](Web-API-WEBGL_multi_draw-multiDrawElementsInstancedWEBGL--c1bbc3ee2f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_multi_draw/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl_multi_draw/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webgl-extension`
- browser-compat: `api.WEBGL_multi_draw`

## Reference text

The **`WEBGL_multi_draw`** extension is part of the
[WebGL API](Web-API-WebGL_API--9deccaa3de.md) and allows you to render more
than one primitive with a single function call. This can improve a WebGL application's performance
as it reduces binding costs in the renderer and speeds up GPU thread time with uniform data.

When this extension is enabled:

- New methods that handle multiple lists of arguments in one call are added
  (see method list below).
- The `gl_DrawID` built-in is added to the shading language.

> [!NOTE]
> This extension is available to both,
> [WebGL 1](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) and
> [WebGL 2](Web-API-WebGL2RenderingContext--17c46985b8.md) contexts.
>
> In shader code, the directive `#extension GL_ANGLE_multi_draw`
> needs to be called to enable the extension.
>
> This extension enables the [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) extension implicitly.

## Instance methods

- [`ext.multiDrawArraysWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawArraysWEBGL--09341670fb.md)
  - : Renders multiple primitives from array data (identical to multiple calls to
    [`drawArrays`](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)).
- [`ext.multiDrawElementsWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawElementsWEBGL--3df9d3cb45.md)
  - : Renders multiple primitives from element array data (identical to multiple calls to
    [`drawElements`](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)).
- [`ext.multiDrawArraysInstancedWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawArraysInstancedWEBGL--ca565faab0.md)
  - : Renders multiple primitives from array data (identical to multiple calls to
    [`drawArraysInstanced`](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md)).
- [`ext.multiDrawElementsInstancedWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawElementsInstancedWEBGL--c1bbc3ee2f.md)
  - : Renders multiple primitives from element array data (identical to multiple calls to
    [`drawElementsInstanced`](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md)).

## Shader extension

Note: Although the extension name is named `WEBGL_multi_draw`,
the extension must be enabled with the `#extension GL_ANGLE_multi_draw`
directive to use the extension in a shader.

When this extension is enabled, the `gl_DrawID` built-in can be used
in shader code. For any `multi*` draw call variant,
the index of the draw `i` may be read by the vertex shader
as `gl_DrawID`. For non-`multi*` calls, the value of
`gl_DrawID` is `0`.

```html
<script type="x-shader/x-vertex">
  #extension GL_ANGLE_multi_draw : require
  void main() {
    gl_Position = vec4(gl_DrawID, 0, 0, 1);
  }
</script>
```

## Examples

### Enabling the extension

WebGL extensions are available using the [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension) method.
For more information, see also [Using Extensions](Web-API-WebGL_API-Using_Extensions--eaec06b076.md)
in the [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md).

```js
let ext = gl.getExtension("WEBGL_multi_draw");
```

### Drawing multiple arrays

Example calls for [`ext.multiDrawArraysWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawArraysWEBGL--09341670fb.md)
and [`ext.multiDrawArraysInstancedWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawArraysInstancedWEBGL--ca565faab0.md):

```js
// multiDrawArrays variant
const firsts = new Int32Array(/* … */);
const counts = new Int32Array(/* … */);
ext.multiDrawArraysWEBGL(gl.TRIANGLES, firsts, 0, counts, 0, firsts.length);
```

```js
// multiDrawArraysInstanced variant
const firsts = new Int32Array(/* … */);
const counts = new Int32Array(/* … */);
const instanceCounts = new Int32Array(/* … */);
ext.multiDrawArraysInstancedWEBGL(
  gl.TRIANGLES,
  firsts,
  0,
  counts,
  0,
  instanceCounts,
  0,
  firsts.length,
);
```

### Drawing multiple elements

Example calls for [`ext.multiDrawElementsWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawElementsWEBGL--3df9d3cb45.md)
and [`ext.multiDrawElementsInstancedWEBGL()`](Web-API-WEBGL_multi_draw-multiDrawElementsInstancedWEBGL--c1bbc3ee2f.md).

Assumes that the indices which have been previously uploaded to the
`ELEMENT_ARRAY_BUFFER` are to be treated as `UNSIGNED_SHORT`.

```js
// multiDrawElements variant
const counts = new Int32Array(/* … */);
const offsets = new Int32Array(/* … */);
ext.multiDrawElementsWEBGL(
  gl.TRIANGLES,
  counts,
  0,
  gl.UNSIGNED_SHORT,
  offsets,
  0,
  counts.length,
);
```

```js
// multiDrawElementsInstanced variant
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WEBGL_multi_draw)

## See also

- [WebGLRenderingContext.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)
- [WebGLRenderingContext.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)
- [ANGLE_instanced_arrays.drawArraysInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawArraysInstancedANGLE--5e3a82838a.md) or
  in WebGL 2: [WebGL2RenderingContext.drawArraysInstanced()](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md)
- [ANGLE_instanced_arrays.drawElementsInstancedANGLE()](Web-API-ANGLE_instanced_arrays-drawElementsInstancedANGLE--c25b053a57.md) or
  in WebGL 2: [WebGL2RenderingContext.drawElementsInstanced()](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md)
