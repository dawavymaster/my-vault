---
title: 'MDN — WebGL2RenderingContext: vertexAttribIPointer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribIPointer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 068299069a3ebce5f508f5f7a12e01fe44e31856108737192f7984d04c0f3767
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — WebGL2RenderingContext: vertexAttribIPointer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext: vertexAttribPointer() method](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribIPointer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/vertexattribipointer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/vertexattribipointer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.vertexAttribIPointer`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.vertexAttribIPointer()`** method
of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) specifies integer data
formats and locations of vertex attributes in a vertex attributes array.

## Syntax

```js-nolint
vertexAttribIPointer(index, size, type, stride, offset)
```

### Parameters

- `index`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the index of the vertex attribute that is to be
    modified.
- `size`
  - : A [GLint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the number of components per vertex attribute.
    Must be 1, 2, 3, or 4.
- `type`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the data type of each component in the array.
    Must be one of: `gl.BYTE`, `gl.UNSIGNED_BYTE`,
    `gl.SHORT`, `gl.UNSIGNED_SHORT`, `gl.INT`, or
    `gl.UNSIGNED_INT`.
- `stride`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) specifying the offset in bytes between the beginning of
    consecutive vertex attributes.
- `offset`
  - : A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying an offset in bytes of the first component in
    the vertex attribute array. Must be a multiple of `type`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Very similar to [WebGLRenderingContext.vertexAttribPointer()](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md). The main
difference is that while values specified by `vertexAttribPointer` are
always interpreted as floating-point values in the shader (even if they were originally
specified as integers in the buffer), this method allows specifying values which are
interpreted as integers in the shader.

## Examples

### Linear Blend Skinning

```js
// Describe the layout of the buffer:
// 1. position
gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 20, 0);
gl.enableVertexAttribArray(0);
// 2. bone weights, normalized to [0, 1]
gl.vertexAttribPointer(1, 4, gl.UNSIGNED_BYTE, true, 20, 12);
gl.enableVertexAttribArray(1);
// 3. bone indices, interpreted as integer
gl.vertexAttribIPointer(2, 4, gl.UNSIGNED_BYTE, 20, 16);
gl.enableVertexAttribArray(2);

// Connect to attributes from the vertex shader
gl.bindAttribLocation(shaderProgram, 0, "position");
gl.bindAttribLocation(shaderProgram, 1, "boneWeights");
gl.bindAttribLocation(shaderProgram, 2, "boneIndices");
```

```html
<script id="shader-vs" type="x-shader/x-vertex">
  #version 300 es

  uniform mat4 mvMatrix;
  uniform mat4 bones[120];

  in vec3 position;
  in vec4 boneWeights;
  in uvec4 boneIndices;//read as 4-component unsigned integer

  void main() {
      vec4 skinnedPosition =
          bones[boneIndices.s] * vec4(position, 1.0) * boneWeights.s +
          bones[boneIndices.t] * vec4(position, 1.0) * boneWeights.t +
          bones[boneIndices.p] * vec4(position, 1.0) * boneWeights.p +
          bones[boneIndices.q] * vec4(position, 1.0) * boneWeights.q;
      gl_Position = mvMatrix * skinnedPosition;
  }
</script>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribIPointer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribIPointer)

## See also

- [WebGLRenderingContext.vertexAttribPointer()](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md)
