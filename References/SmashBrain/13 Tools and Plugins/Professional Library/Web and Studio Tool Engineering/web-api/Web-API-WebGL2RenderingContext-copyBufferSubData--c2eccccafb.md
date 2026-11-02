---
title: 'MDN — WebGL2RenderingContext: copyBufferSubData() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyBufferSubData
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff05e726ff02b84873ee705cb14c4ed3129dd59e60d080e25c8ed3aabde55816
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — WebGL2RenderingContext: copyBufferSubData() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGL2RenderingContext: getBufferSubData() method](Web-API-WebGL2RenderingContext-getBufferSubData--f5130b9756.md) · [WebGLRenderingContext: bufferData() method](Web-API-WebGLRenderingContext-bufferData--98fb6932fb.md) · [WebGLRenderingContext: getBufferParameter() method](Web-API-WebGLRenderingContext-getBufferParameter--6483fa5b4f.md) · [WebGL: 2D and 3D graphics for the web](Web-API-WebGL_API--9deccaa3de.md) · [WebGL types](Web-API-WebGL_API-Types--fcae344f99.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyBufferSubData) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/copybuffersubdata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/copybuffersubdata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGL2RenderingContext.copyBufferSubData`

## Reference text

*[worker availability: see upstream page]*

The **`WebGL2RenderingContext.copyBufferSubData()`** method of
the [WebGL 2 API](Web-API-WebGL_API--9deccaa3de.md) copies part of the data of a
buffer to another buffer.

## Syntax

```js-nolint
copyBufferSubData(readTarget, writeTarget, readOffset, writeOffset, size)
```

### Parameters

- `readTarget`, `writeTarget`
  - : A [GLenum](Web-API-WebGL_API-Types--fcae344f99.md) specifying the binding point (target) from whose data store
    should be read or written. Possible values:
    - `gl.ARRAY_BUFFER`: Buffer containing vertex attributes, such as
      vertex coordinates, texture coordinate data, or vertex color data.
    - `gl.ELEMENT_ARRAY_BUFFER`: Buffer used for element indices.
    - `gl.COPY_READ_BUFFER`: Buffer for copying from one buffer object to
      another (provided specifically for copy operations).
    - `gl.COPY_WRITE_BUFFER`: Buffer for copying from one buffer object to
      another (provided specifically for copy operations).
    - `gl.TRANSFORM_FEEDBACK_BUFFER`: Buffer for transform feedback
      operations.
    - `gl.UNIFORM_BUFFER`: Buffer used for storing uniform blocks.
    - `gl.PIXEL_PACK_BUFFER`: Buffer used for pixel transfer operations.
    - `gl.PIXEL_UNPACK_BUFFER`: Buffer used for pixel transfer operations.

- `readOffset`, `writeOffset`
  - : A [GLintptr](Web-API-WebGL_API-Types--fcae344f99.md) specifying the byte offset from which to start reading
    from or writing to the buffer.
- `size`
  - : A [GLsizei](Web-API-WebGL_API-Types--fcae344f99.md) in bytes specifying the size of the data to be copied from
    `readTarget` to `writeTarget`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

```js
const srcBuffer = gl.createBuffer();
const dstBuffer = gl.createBuffer();

const data = new Float32Array(vertices);
const length = vertices.length * 4;

gl.bindBuffer(gl.ARRAY_BUFFER, srcBuffer);
gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
gl.bindBuffer(gl.COPY_READ_BUFFER, srcBuffer);

gl.bindBuffer(gl.ARRAY_BUFFER, dstBuffer);
gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(length), gl.STATIC_DRAW);

gl.copyBufferSubData(gl.COPY_READ_BUFFER, gl.ARRAY_BUFFER, 0, 0, length);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyBufferSubData)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/copyBufferSubData)

## See also

- [WebGLRenderingContext.bufferData()](Web-API-WebGLRenderingContext-bufferData--98fb6932fb.md)
- [WebGLRenderingContext.bufferSubData()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bufferSubData)
- [WebGLRenderingContext.getBufferParameter()](Web-API-WebGLRenderingContext-getBufferParameter--6483fa5b4f.md)
- [WebGL2RenderingContext.getBufferSubData()](Web-API-WebGL2RenderingContext-getBufferSubData--f5130b9756.md)
