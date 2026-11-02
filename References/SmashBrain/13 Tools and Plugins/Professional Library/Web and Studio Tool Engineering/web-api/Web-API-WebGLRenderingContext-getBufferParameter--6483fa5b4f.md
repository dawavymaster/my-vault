---
title: 'MDN — WebGLRenderingContext: getBufferParameter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getBufferParameter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6dff8960329d5e34f87d2ff61746c66025ea5293485b3e4298284f0c209c07f3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — WebGLRenderingContext: getBufferParameter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: bindBuffer() method](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md) · [WebGLRenderingContext: bufferData() method](Web-API-WebGLRenderingContext-bufferData--98fb6932fb.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getBufferParameter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getbufferparameter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/getbufferparameter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.getBufferParameter`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.getBufferParameter()`** method of
the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) returns information about the
buffer.

## Syntax

```js-nolint
getBufferParameter(target, pname)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the target buffer object. Possible values:
    - `gl.ARRAY_BUFFER`
      - : Buffer containing vertex attributes, such as
        vertex coordinates, texture coordinate data, or vertex color data.
    - `gl.ELEMENT_ARRAY_BUFFER`
      - : Buffer used for element indices.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
    the following values are available additionally:
    - `gl.COPY_READ_BUFFER`
      - : Buffer for copying from one buffer object to another.
    - `gl.COPY_WRITE_BUFFER`
      - : Buffer for copying from one buffer object to another.
    - `gl.TRANSFORM_FEEDBACK_BUFFER`
      - : Buffer for transform feedback operations.
    - `gl.UNIFORM_BUFFER`
      - : Buffer used for storing uniform blocks.
    - `gl.PIXEL_PACK_BUFFER`
      - : Buffer used for pixel transfer operations.
    - `gl.PIXEL_UNPACK_BUFFER`
      - : Buffer used for pixel transfer operations.

- `pname`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying information to query. Possible values:
    - `gl.BUFFER_SIZE`
      - : Returns a [GLint](Web-API-WebGL_API-Types--fcae344f99.md) indicating the size
        of the buffer in bytes.
    - `gl.BUFFER_USAGE`
      - : Returns a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) indicating the
        usage pattern of the buffer. One of the following:
        - `gl.STATIC_DRAW`
        - `gl.DYNAMIC_DRAW`
        - `gl.STREAM_DRAW`

        When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md),
        the following values are available additionally:
        - `gl.STATIC_READ`
        - `gl.DYNAMIC_READ`
        - `gl.STREAM_READ`
        - `gl.STATIC_COPY`
        - `gl.DYNAMIC_COPY`
        - `gl.STREAM_COPY`

### Return value

Depends on the requested information (as specified with `pname`). Either a
[GLint](Web-API-WebGL_API-Types--fcae344f99.md) or a [GLenum](Web-API-WebGL_API-Types--fcae344f99.md).

## Examples

```js
gl.getBufferParameter(gl.ARRAY_BUFFER, gl.BUFFER_SIZE);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getBufferParameter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getBufferParameter)

## See also

- [WebGLRenderingContext.bindBuffer()](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md)
- [WebGLRenderingContext.createBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createBuffer)
- [WebGLRenderingContext.deleteBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteBuffer)
- [WebGLRenderingContext.bufferData()](Web-API-WebGLRenderingContext-bufferData--98fb6932fb.md)
- Other buffers: [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer), [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
