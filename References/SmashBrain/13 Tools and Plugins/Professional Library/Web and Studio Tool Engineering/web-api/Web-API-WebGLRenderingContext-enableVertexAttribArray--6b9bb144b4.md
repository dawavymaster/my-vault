---
title: 'MDN — WebGLRenderingContext: enableVertexAttribArray() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/enableVertexAttribArray
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 976dab4ec024c1818867c6f31f17e89702b0dd71da474efb85e9284e5497035e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 526
---

# MDN — WebGLRenderingContext: enableVertexAttribArray() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) · [WebGLRenderingContext: bindBuffer() method](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md) · [WebGLRenderingContext: drawArrays() method](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md) · [WebGLRenderingContext: getError() method](Web-API-WebGLRenderingContext-getError--4c49d9ade0.md) · [WebGLRenderingContext: getVertexAttrib() method](Web-API-WebGLRenderingContext-getVertexAttrib--b1722774b6.md) · [WebGLRenderingContext: vertexAttrib1234fv() method](Web-API-WebGLRenderingContext-vertexAttrib--3778d5ab18.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/enableVertexAttribArray) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/enablevertexattribarray/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/enablevertexattribarray/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebGLRenderingContext.enableVertexAttribArray`

## Reference text

*[worker availability: see upstream page]*

The [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) method
**`enableVertexAttribArray()`**, part of the [WebGL API](Web-API-WebGL_API--9deccaa3de.md), turns on the generic vertex
attribute array at the specified index into the list of attribute arrays.

> [!NOTE]
> You can disable the attribute array by calling
> [disableVertexAttribArray()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/disableVertexAttribArray).

In WebGL, values that apply to a specific vertex are stored in [attributes](Web-API-WebGL_API-Data--f01b3e84ad.md). These are only
available to the JavaScript code and the vertex shader. Attributes are referenced by an
index number into the list of attributes maintained by the GPU. Some vertex attribute
indices may have predefined purposes, depending on the platform and/or the GPU. Others
are assigned by the WebGL layer when you create the attributes.

Either way, since attributes cannot be used unless enabled, and are disabled by
default, you need to call `enableVertexAttribArray()` to enable individual
attributes so that they can be used. Once that's been done, other methods can be used to
access the attribute, including [vertexAttribPointer()](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md), [vertexAttrib*()](Web-API-WebGLRenderingContext-vertexAttrib--3778d5ab18.md), and [getVertexAttrib()](Web-API-WebGLRenderingContext-getVertexAttrib--b1722774b6.md).

## Syntax

```js-nolint
enableVertexAttribArray(index)
```

### Parameters

- `index`
  - : A [GLuint](Web-API-WebGL_API-Types--fcae344f99.md) specifying the index number that uniquely identifies the
    vertex attribute to enable. If you know the name of the attribute but not its index,
    you can get the index by calling [getAttribLocation()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getAttribLocation).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Errors

To check for errors after calling `enableVertexAttribArray()`, call
[getError()](Web-API-WebGLRenderingContext-getError--4c49d9ade0.md).

- `WebGLRenderingContext.INVALID_VALUE`
  - : The specified `index` is invalid; that is, it's greater than or equal to
    the maximum number of entries permitted in the context's vertex attribute list, as
    indicated by the value of `WebGLRenderingContext.MAX_VERTEX_ATTRIBS`.

## Examples

This code — a snippet taken from the full example [A basic 2D WebGL animation example](Web-API-WebGL_API-Basic_2D_animation_example--7b0b78dc86.md) — shows the use of `enableVertexArray()` to activate
the attribute that will be used by the WebGL layer to pass individual vertexes from the
vertex buffer into the vertex shader function.

```js
gl.bindBuffer(gl.ARRAY_BUFFER, vertexBuffer);

aVertexPosition = gl.getAttribLocation(shaderProgram, "aVertexPosition");

gl.enableVertexAttribArray(aVertexPosition);
gl.vertexAttribPointer(
  aVertexPosition,
  vertexNumComponents,
  gl.FLOAT,
  false,
  0,
  0,
);

gl.drawArrays(gl.TRIANGLES, 0, vertexCount);
```

> [!NOTE]
> This code snippet is taken from [the function `animateScene()`](Web-API-WebGL_API-Basic_2D_animation_example--7b0b78dc86.md) in "A basic 2D WebGL animation example." See
> that article for the full sample and to see the resulting animation in action.

This code sets the buffer of vertexes that will be used to draw the triangles of the
shape by calling [bindBuffer()](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md). Then
the vertex position attribute's index is obtained from the shader program by calling
[getAttribLocation()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getAttribLocation).

With the index of the vertex position attribute now available in
`aVertexPosition`, we call `enableVertexAttribArray()` to enable
the position attribute so it can be used by the shader program (in particular, by the
vertex shader).

Then the vertex buffer is bound to the `aVertexPosition` attribute by
calling [vertexAttribPointer()](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md). This step is not obvious, since this binding is almost a
side effect. But as a result, accessing `aVertexPosition` now obtains data
from the vertex buffer.

With the association in place between the vertex buffer for our shape and the
`aVertexPosition` attribute used to deliver vertexes one by one into the
vertex shader, we're ready to draw the shape by calling
[drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/enableVertexAttribArray)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/enableVertexAttribArray)

## See also

- [Data in WebGL](Web-API-WebGL_API-Data--f01b3e84ad.md)
- [Adding 2D content to a WebGL context](Web-API-WebGL_API-Tutorial-Adding_2D_content_to_a_WebGL_context--d93bb47c4e.md)
- [A basic 2D WebGL animation sample](Web-API-WebGL_API-Basic_2D_animation_example--7b0b78dc86.md)
- [disableVertexAttribArray()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/disableVertexAttribArray)
