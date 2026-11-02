---
title: 'MDN — WebGLRenderingContext: getActiveUniform() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getActiveUniform
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ecb6bab9c3bbe1011b72c7691cb87a3ba276cd0de24a390998b147948ebb7e50
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
---

# MDN — WebGLRenderingContext: getActiveUniform() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) · [WebGLRenderingContext: getProgramParameter() method](Web-API-WebGLRenderingContext-getProgramParameter--a4c8fa533d.md) · [WebGLRenderingContext: getUniformLocation() method](Web-API-WebGLRenderingContext-getUniformLocation--325fe314cd.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getActiveUniform) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getactiveuniform/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getactiveuniform/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getActiveUniform`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getActiveUniform()`** method of
the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns a
[WebGLActiveInfo](https://developer.mozilla.org/en-US/docs/Web/API/WebGLActiveInfo) object containing size, type, and name of a uniform
attribute. It is generally used when querying unknown uniforms either for debugging or
generic library creation.

## Syntax

```js-nolint
getActiveUniform(program, index)
```

### Parameters

- `program`
  - : A [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) specifying the WebGL shader program from which to
    obtain the uniform variable's information.
- `index`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the index of the uniform attribute to get. This
    value is an index 0 to N - 1 as returned
    by [gl.getProgramParameter(program, gl.ACTIVE_UNIFORMS)](Web-API-WebGLRenderingContext-getProgramParameter--a4c8fa533d.md).

### Return value

A [WebGLActiveInfo](https://developer.mozilla.org/en-US/docs/Web/API/WebGLActiveInfo) object describing the uniform.

The `type` attribute of the return value will be one of the following:

- `gl.FLOAT`
- `gl.FLOAT_VEC2`
- `gl.FLOAT_VEC3`
- `gl.FLOAT_VEC4`
- `gl.INT`
- `gl.INT_VEC2`
- `gl.INT_VEC3`
- `gl.INT_VEC4`
- `gl.BOOL`
- `gl.BOOL_VEC2`
- `gl.BOOL_VEC3`
- `gl.BOOL_VEC4`
- `gl.FLOAT_MAT2`
- `gl.FLOAT_MAT3`
- `gl.FLOAT_MAT4`
- `gl.SAMPLER_2D`
- `gl.SAMPLER_CUBE`
- When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md), the
  following values are possible additionally:
  - `gl.UNSIGNED_INT`
  - `gl.UNSIGNED_INT_VEC2`
  - `gl.UNSIGNED_INT_VEC3`
  - `gl.UNSIGNED_INT_VEC4`
  - `gl.FLOAT_MAT2x3`
  - `gl.FLOAT_MAT2x4`
  - `gl.FLOAT_MAT3x2`
  - `gl.FLOAT_MAT3x4`
  - `gl.FLOAT_MAT4x2`
  - `gl.FLOAT_MAT4x3`
  - `gl.SAMPLER_3D`
  - `gl.SAMPLER_2D_SHADOW`
  - `gl.SAMPLER_2D_ARRAY`
  - `gl.SAMPLER_2D_ARRAY_SHADOW`
  - `gl.SAMPLER_CUBE_SHADOW`
  - `gl.INT_SAMPLER_2D`
  - `gl.INT_SAMPLER_3D`
  - `gl.INT_SAMPLER_CUBE`
  - `gl.INT_SAMPLER_2D_ARRAY`
  - `gl.UNSIGNED_INT_SAMPLER_2D`
  - `gl.UNSIGNED_INT_SAMPLER_3D`
  - `gl.UNSIGNED_INT_SAMPLER_CUBE`
  - `gl.UNSIGNED_INT_SAMPLER_2D_ARRAY`

When `gl.linkProgram` is called, WebGL creates a list of active uniforms.
These are possible values of the `name` attribute of return values of
`getActiveUniform`. WebGL
generates one or more entries in the list depending on the declared type of the uniform
in the shader:

- Single basic type: one entry with the name of the uniform. E.g.
  `uniform vec4 a;` will result in `a`.
- Array of basic type: one entry with the name of the uniform suffixed with
  `[0]`. E.g. `uniform vec4 b[];` will result in
  `b[0]`.
- Struct type: one entry for each member of the struct. E.g.
  `uniform struct { float foo; vec4 bar; } c;` will result in
  `c.foo` and `c.bar`.
- Arrays of structs or arrays: each entry of the array will generate its own entries.
  E.g. `uniform struct { float foo; vec4 bar; } d[2];` will result in:
  - `d[0].foo`
  - `d[0].bar`
  - `d[1].foo`
  - `d[1].bar`

- Uniform blocks: one entry for each member. If the uniform block has an instance
  name, the block name is prefixed. E.g. `uniform Block { float foo; };` will
  result in `foo`, and `uniform Block { float bar; } e;` will
  result in `e.bar`.

The `size` attribute of the return value corresponds to the length of the
array for uniforms declared as arrays. Otherwise, it is 1 (this includes interface
blocks instanced with arrays).

### Exceptions

- `gl.INVALID_VALUE` is generated if the program
  [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) is invalid (not linked, deleted, etc.).
- `gl.INVALID_VALUE` is generated if index is not in the range \[0,
  `gl.getProgramParameter(program, gl.ACTIVE_UNIFORMS)` - 1].

## Examples

```js
const numUniforms = gl.getProgramParameter(program, gl.ACTIVE_UNIFORMS);
for (let i = 0; i < numUniforms; ++i) {
  const info = gl.getActiveUniform(program, i);
  console.log("name:", info.name, "type:", info.type, "size:", info.size);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getActiveUniform)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getActiveUniform)

## See also

- [WebGLActiveInfo](https://developer.mozilla.org/en-US/docs/Web/API/WebGLActiveInfo)
- [WebGLRenderingContext.getUniformLocation()](Web-API-WebGLRenderingContext-getUniformLocation--325fe314cd.md)
