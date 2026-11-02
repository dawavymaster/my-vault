---
title: 'MDN — WebGLRenderingContext: vertexAttrib[1234]f[v]() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/vertexAttrib
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e1e0422e4f62cc631d851aac4ed174aeba213e2594cec2e83abe55e5609afb9f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — WebGLRenderingContext: vertexAttrib[1234]f[v]() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: enableVertexAttribArray() method](Web-API-WebGLRenderingContext-enableVertexAttribArray--6b9bb144b4.md) · [WebGLRenderingContext: getVertexAttrib() method](Web-API-WebGLRenderingContext-getVertexAttrib--b1722774b6.md) · [WebGLRenderingContext: vertexAttribPointer() method](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/vertexAttrib) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/vertexattrib/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/vertexattrib/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.vertexAttrib1f`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.vertexAttrib[1234]f[v]()`**
methods of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) specify constant
values for generic vertex attributes.

## Syntax

```js-nolint
vertexAttrib1f(index, v0)
vertexAttrib2f(index, v0, v1)
vertexAttrib3f(index, v0, v1, v2)
vertexAttrib4f(index, v0, v1, v2, v3)

vertexAttrib1fv(index, value)
vertexAttrib2fv(index, value)
vertexAttrib3fv(index, value)
vertexAttrib4fv(index, value)
```

### Parameters

- `index`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the position of the vertex attribute to be
    modified.
- `v0`, `v1`, `v2`, `v3`
  - : A floating point [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) for the vertex attribute value.
- `value`
  - : A [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) for floating point vector vertex attribute values.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

While vertex attributes are usually used to specify values which are different for each
vertex (using [vertexAttribPointer](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md)), it can be useful to specify a constant value.
For example, if you have a shader which has a `color` vertex attribute, but you want to draw everything in a single color, you can use `vertexAttrib` to achieve that without creating a buffer filled with only one value or having to create a separate shader which uses a uniform for the color.

This value will be used if a bound array buffer has not been enabled with
[enableVertexAttribArray](Web-API-WebGLRenderingContext-enableVertexAttribArray--6b9bb144b4.md).

Attributes may be matrices, in which case columns of the matrix must be loaded into
successive vertex attribute slots.

The values set with `vertexAttrib` are context-global; that is, they aren't part of the shader state
(like generic vertex attribute indexes to shader variable bindings) and aren't part of
the vertex array object state (like enabled vertex attribute arrays). The only way to
change the values is by calling this function again.

## Examples

```js
const index = gl.getAttribLocation(shaderProgram, "foobar");
// Either set each component individually:
gl.vertexAttrib3f(index, 10.0, 5.0, 2.0);
// Or provide a Float32Array:
const floatArray = new Float32Array([10.0, 5.0, 2.0]);
gl.vertexAttrib3fv(index, floatArray);
```

```js
// We want to load the following 3x3 matrix into attribute named "matrix3x3"
// 0 1 2
// 3 4 5
// 6 7 8
const matrix3x3Location = gl.getAttribLocation(shaderProgram, "matrix3x3");
gl.vertexAttrib3f(matrix3x3Location, 0, 3, 6);
gl.vertexAttrib3f(matrix3x3Location + 1, 1, 4, 7);
gl.vertexAttrib3f(matrix3x3Location + 2, 2, 5, 8);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/vertexAttrib)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/vertexAttrib)

## See also

- [WebGLRenderingContext.getVertexAttrib()](Web-API-WebGLRenderingContext-getVertexAttrib--b1722774b6.md)
