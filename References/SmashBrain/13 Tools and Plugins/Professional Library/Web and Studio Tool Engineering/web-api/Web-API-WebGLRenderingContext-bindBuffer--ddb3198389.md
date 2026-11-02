---
title: 'MDN — WebGLRenderingContext: bindBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c1a8bd493de43744a8ac24ec2917d080c4650235c36b8959efc244448239cbf2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 215
---

# MDN — WebGLRenderingContext: bindBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/bindbuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/bindbuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.bindBuffer`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext.bindBuffer()`** method of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md) binds a given
[WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) to a target.

## Syntax

```js-nolint
bindBuffer(target, buffer)
```

### Parameters

- `target`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target). Possible values:
    - `gl.ARRAY_BUFFER`
      - : Buffer containing vertex attributes, such as
        vertex coordinates, texture coordinate data, or vertex color data.
    - `gl.ELEMENT_ARRAY_BUFFER`
      - : Buffer used for element indices.

    When using a [WebGL 2 context](Web-API-WebGL2RenderingContext--17c46985b8.md), the following values are available additionally:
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

- `buffer`
  - : A [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) to bind.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

Only one target can be bound to a given [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer). An attempt to bind
the buffer to another target will throw an `INVALID_OPERATION` error and the
current buffer binding will remain the same.

A [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) which has been marked for deletion with
[deleteBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteBuffer) cannot be
(re-)bound. An attempt to do so will generate an `INVALID_OPERATION` error,
and the current binding will remain untouched.

## Examples

### Binding a buffer to a target

```js
const canvas = document.getElementById("canvas");
const gl = canvas.getContext("webgl");
const buffer = gl.createBuffer();

gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
```

### Getting current bindings

To check the current buffer bindings, query the `ARRAY_BUFFER_BINDING`
and `ELEMENT_ARRAY_BUFFER_BINDING` constants.

```js
gl.getParameter(gl.ARRAY_BUFFER_BINDING);
gl.getParameter(gl.ELEMENT_ARRAY_BUFFER_BINDING);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindBuffer)

## See also

- [WebGLRenderingContext.createBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createBuffer)
- [WebGLRenderingContext.deleteBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteBuffer)
- [WebGLRenderingContext.isBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isBuffer)
- Other buffers: [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer), [WebGLRenderbuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderbuffer)
