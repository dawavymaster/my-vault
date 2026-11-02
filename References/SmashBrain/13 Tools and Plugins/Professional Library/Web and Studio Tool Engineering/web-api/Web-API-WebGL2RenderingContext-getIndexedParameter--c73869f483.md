---
title: 'MDN — WebGL2RenderingContext: getIndexedParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getIndexedParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 55867c9ff905322ccdc9b774b72bdf538c1971a55a8a94ed6baa8988da4a3b78
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — WebGL2RenderingContext: getIndexedParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [OES_draw_buffers_indexed](Web-API-OES_draw_buffers_indexed--811ee7ab21.md) · [WebGLRenderingContext: getParameter() method](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getIndexedParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getindexedparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/getindexedparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.getIndexedParameter`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.getIndexedParameter()`** method
of the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) returns indexed
information about a given `target`.

## Syntax

```js-nolint
getIndexedParameter(target, index)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the target for which to return information.
    Possible values:
    - `gl.TRANSFORM_FEEDBACK_BUFFER_BINDING`: Returns a
      [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer).
    - `gl.TRANSFORM_FEEDBACK_BUFFER_SIZE`: Returns a
      [GLsizeiptr](Web-API-WebGL_API-Types--fcae344f99.md).
    - `gl.TRANSFORM_FEEDBACK_BUFFER_START`: Returns a
      [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md).
    - `gl.UNIFORM_BUFFER_BINDING`: Returns a [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer).
    - `gl.UNIFORM_BUFFER_SIZE`: Returns a [GLsizeiptr](Web-API-WebGL_API-Types--fcae344f99.md).
    - `gl.UNIFORM_BUFFER_START`: Returns a [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md).

    When using the [OES_draw_buffers_indexed](Web-API-OES_draw_buffers_indexed--811ee7ab21.md) WebGL 2 extension, the following values are available additionally:
    - `gl.BLEND_EQUATION_RGB`: Returns the RGB blend equation for the draw buffer at `index`.
    - `gl.BLEND_EQUATION_ALPHA`: Returns the alpha blend equation for the draw buffer at `index`.
    - `gl.BLEND_SRC_RGB`: Returns the source RGB blend function for the draw buffer at `index`.
    - `gl.BLEND_SRC_ALPHA`: Returns the source alpha blend function for the draw buffer at `index`.
    - `gl.BLEND_DST_RGB`: Returns the destination RGB blend function for the draw buffer at `index`.
    - `gl.BLEND_DST_ALPHA`: Returns the destination alpha blend function for the draw buffer at `index`.
    - `gl.COLOR_WRITEMASK`: Returns an array containing color components are enabled for the draw buffer at `index`.

- `index`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the index of the `target` that is
    queried.

### Return value

Depends on the requested information (as specified with `target`).

## Examples

```js
const binding = gl.getIndexedParameter(gl.TRANSFORM_FEEDBACK_BUFFER_BINDING, 0);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getIndexedParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getIndexedParameter)

## See also

- [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)
