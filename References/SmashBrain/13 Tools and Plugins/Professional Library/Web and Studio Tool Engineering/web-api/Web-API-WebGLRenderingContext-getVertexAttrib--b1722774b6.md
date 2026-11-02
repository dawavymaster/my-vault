---
title: 'MDN — WebGLRenderingContext: getVertexAttrib() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getVertexAttrib
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 325da56b481afb0a29ffca55df8761e08484a2920987edaba6b8979378007431
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — WebGLRenderingContext: getVertexAttrib() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getVertexAttrib) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getvertexattrib/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getvertexattrib/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getVertexAttrib`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getVertexAttrib()`** method of the
[WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns information about a vertex
attribute at a given position.

## Syntax

```js-nolint
getVertexAttrib(index, pname)
```

### Parameters

- `index`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the index of the vertex attribute.
- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the information to query. Possible values:
    - `gl.VERTEX_ATTRIB_ARRAY_BUFFER_BINDING`
      - : Returns the currently bound [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer).
    - `gl.VERTEX_ATTRIB_ARRAY_ENABLED`
      - : Returns a [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) that is `true` if the vertex attribute is enabled at this `index`. Otherwise `false`.
    - `gl.VERTEX_ATTRIB_ARRAY_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the size of an element of the vertex array.
    - `gl.VERTEX_ATTRIB_ARRAY_STRIDE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the number of bytes between successive elements in the array. 0 means
        that the elements are sequential.
    - `gl.VERTEX_ATTRIB_ARRAY_TYPE`
      - : Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md)
        representing the array type. One of
        - `gl.BYTE`
        - `gl.UNSIGNED_BYTE`
        - `gl.SHORT`,
        - `gl.UNSIGNED_SHORT`
        - `gl.FLOAT`

    - `gl.VERTEX_ATTRIB_ARRAY_NORMALIZED`
      - : Returns a
        [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) that is true if fixed-point data types are normalized for
        the vertex attribute array at the given `index`.
    - `gl.CURRENT_VERTEX_ATTRIB`
      - : Returns a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)
        (with 4 elements) representing the current value of the vertex attribute at the
        given `index`.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.VERTEX_ATTRIB_ARRAY_INTEGER`
      - : Returns a
        [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating whether an integer data type is in
        the vertex attribute array at the given `index`.
    - `gl.VERTEX_ATTRIB_ARRAY_DIVISOR`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md)
        describing the frequency divisor used for instanced rendering.

    When using the [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md) extension:
    - `ext.VERTEX_ATTRIB_ARRAY_DIVISOR_ANGLE`
      - : Returns a
        [GLint](Web-API-WebGL_API-Types--fcae344f99.md) describing the frequency divisor used for instanced
        rendering.

### Return value

Returns the requested vertex attribute information (as specified with
`pname`).

## Examples

```js
gl.getVertexAttrib(0, gl.VERTEX_ATTRIB_ARRAY_BUFFER_BINDING);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getVertexAttrib)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getVertexAttrib)

## See also

- [WebGLRenderingContext.getVertexAttribOffset()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getVertexAttribOffset)
- [ANGLE_instanced_arrays](Web-API-ANGLE_instanced_arrays--cb20566314.md)
