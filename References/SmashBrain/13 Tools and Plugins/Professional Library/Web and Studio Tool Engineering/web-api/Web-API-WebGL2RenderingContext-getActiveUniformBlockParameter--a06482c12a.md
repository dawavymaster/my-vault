---
title: 'MDN — WebGL2RenderingContext: getActiveUniformBlockParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniformBlockParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cfc4f1e93f47469ac20ef1897e42abee4d9164bbcc5aa9fd524e4319653283dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 167
---

# MDN — WebGL2RenderingContext: getActiveUniformBlockParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext: getActiveUniforms() method](Web-API-WebGL2RenderingContext-getActiveUniforms--8359122705.md) · [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniformBlockParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getactiveuniformblockparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getactiveuniformblockparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.getActiveUniformBlockParameter`

## Reference text

*[worker availability: see upstream page]*

The
**`WebGL2RenderingContext.getActiveUniformBlockParameter()`**
method of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) retrieves
information about an active uniform block within a [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).

## Syntax

```js-nolint
getActiveUniformBlockParameter(program, uniformBlockIndex, pname)
```

### Parameters

- `program`
  - : A [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) containing the active uniform block.
- `uniformBlockIndex`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the index of the active uniform block within the
    program.
- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying which information to query. Possible values:
    - `gl.UNIFORM_BLOCK_BINDING`
      - : Returns a [GLuint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the uniform buffer binding point.
    - `gl.UNIFORM_BLOCK_DATA_SIZE`
      - : Returns a [GLuint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the minimum total buffer object size.
    - `gl.UNIFORM_BLOCK_ACTIVE_UNIFORMS`
      - : Returns a [GLuint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the number of active uniforms in the uniform block.
    - `gl.UNIFORM_BLOCK_ACTIVE_UNIFORM_INDICES`
      - : Returns a
        [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) indicating the list of active uniforms in the uniform
        block.
    - `gl.UNIFORM_BLOCK_REFERENCED_BY_VERTEX_SHADER`
      - : Returns a
        [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating whether the uniform block is referenced by the
        vertex shader.
    - `gl.UNIFORM_BLOCK_REFERENCED_BY_FRAGMENT_SHADER`
      - : Returns a
        [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating whether the uniform block is referenced by the
        fragment shader.

### Return value

Depends on which information is requested using the `pname` parameter. If an
error occurs, [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) is returned.

## Examples

```js
const blockSize = gl.getActiveUniformBlockParameter(
  program,
  blockIndex,
  gl.UNIFORM_BLOCK_DATA_SIZE,
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniformBlockParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniformBlockParameter)

## See also

- [WebGL2RenderingContext.getActiveUniforms()](Web-API-WebGL2RenderingContext-getActiveUniforms--8359122705.md)
