---
title: 'MDN — WebGLRenderingContext: getProgramParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getProgramParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aee7be5d1a237783df025d78bcee42bfb858a6d9668a177b535b3b4909e58eaf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — WebGLRenderingContext: getProgramParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getProgramParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getprogramparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getprogramparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getProgramParameter`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getProgramParameter()`** method of
the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns information about the
given program.

## Syntax

```js-nolint
getProgramParameter(program, pname)
```

### Parameters

- `program`
  - : A [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md) to get parameter information from.
- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the information to query. Possible values:
    - `gl.DELETE_STATUS`
      - : Returns a [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating
        whether or not the program is flagged for deletion.
    - `gl.LINK_STATUS`
      - : Returns a [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating
        whether or not the last link operation was successful.
    - `gl.VALIDATE_STATUS`
      - : Returns a [GLboolean](Web-API-WebGL_API-Types--fcae344f99.md) indicating
        whether or not the last validation operation was successful.
    - `gl.ATTACHED_SHADERS`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of attached shaders to a program.
    - `gl.ACTIVE_ATTRIBUTES`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of active attribute variables to a program.
    - `gl.ACTIVE_UNIFORMS`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        number of active uniform variables to a program.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.TRANSFORM_FEEDBACK_BUFFER_MODE`
      - : Returns a
        [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the buffer mode when transform feedback is
        active. May be `gl.SEPARATE_ATTRIBS` or
        `gl.INTERLEAVED_ATTRIBS`.
    - `gl.TRANSFORM_FEEDBACK_VARYINGS`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the number of varying variables to capture in transform feedback
        mode.
    - `gl.ACTIVE_UNIFORM_BLOCKS`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md)
        indicating the number of uniform blocks containing active uniforms.

### Return value

Returns the requested program information (as specified with `pname`).

## Examples

```js
gl.getProgramParameter(program, gl.DELETE_STATUS);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getProgramParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getProgramParameter)

## See also

- [WebGLRenderingContext.getShaderParameter()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderParameter)
