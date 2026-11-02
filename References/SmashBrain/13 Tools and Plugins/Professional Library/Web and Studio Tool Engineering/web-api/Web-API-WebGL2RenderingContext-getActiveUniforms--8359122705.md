---
title: 'MDN — WebGL2RenderingContext: getActiveUniforms() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniforms
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 478221feb94a584eaa4b2b81745297f4e860d72c77f0ac7b5301b0dc7ca31f44
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 170
---

# MDN — WebGL2RenderingContext: getActiveUniforms() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext: getActiveUniformBlockParameter() method](Web-API-WebGL2RenderingContext-getActiveUniformBlockParameter--a06482c12a.md) · [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) · [WebGLRenderingContext: getUniform() method](Web-API-WebGLRenderingContext-getUniform--886a4a2cc7.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniforms) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getactiveuniforms/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getactiveuniforms/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.getActiveUniforms`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.getActiveUniforms()`** method of
the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) retrieves information about
active uniforms within a [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).

## Syntax

```js-nolint
getActiveUniforms(program, uniformIndices, pname)
```

### Parameters

- `program`
  - : A [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) containing the active uniforms.
- `uniformIndices`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the indices of the active
    uniforms to query.
- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying which information to query. Possible values:
    - `gl.UNIFORM_TYPE`
      - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the [types of the uniforms](Web-API-WebGLRenderingContext-getUniform--886a4a2cc7.md).
    - `gl.UNIFORM_SIZE`
      - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the sizes of the uniforms.
    - `gl.UNIFORM_BLOCK_INDEX`
      - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the block indices of the uniforms.
    - `gl.UNIFORM_OFFSET`
      - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the uniform buffer offsets.
    - `gl.UNIFORM_ARRAY_STRIDE`
      - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the strides between the elements.
    - `gl.UNIFORM_MATRIX_STRIDE`
      - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the strides between columns of a column-major
        matrix or a row-major matrix.
    - `gl.UNIFORM_IS_ROW_MAJOR`
      - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of
        [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating whether each of the uniforms is a row-major
        matrix or not.

### Return value

Depends on which information is requested using the `pname` parameter.

## Examples

```js
const uniformIndices = gl.getUniformIndices(program, [
  "UBORed",
  "UBOGreen",
  "UBOBlue",
]);
const uniformOffsets = gl.getActiveUniforms(
  program,
  uniformIndices,
  gl.UNIFORM_OFFSET,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniforms)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniforms)

## See also

- [WebGL2RenderingContext.getActiveUniformBlockParameter()](Web-API-WebGL2RenderingContext-getActiveUniformBlockParameter--a06482c12a.md)
