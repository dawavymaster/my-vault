---
title: MDN — WebGL2RenderingContext
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 21d70f269b640ed38417a3aeb8eb0d5228dc504b600b7854ef1053c702ce978a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 828
---

# MDN — WebGL2RenderingContext

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLCanvasElement: getContext() method](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) · [WebGL2RenderingContext: bufferData() method](Web-API-WebGL2RenderingContext-bufferData--e1e76b7123.md) · [WebGL2RenderingContext: bufferSubData() method](Web-API-WebGL2RenderingContext-bufferSubData--3fd95c03f8.md) · [WebGL2RenderingContext: clientWaitSync() method](Web-API-WebGL2RenderingContext-clientWaitSync--43c62c2607.md) · [WebGL2RenderingContext: compressedTexImage3D() method](Web-API-WebGL2RenderingContext-compressedTexImage3D--0983fd7676.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webgl2renderingcontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebGL2RenderingContext`

## Reference text

*[worker availability: see upstream page]*

The **WebGL2RenderingContext** interface provides the OpenGL ES 3.0 rendering context for the drawing surface of an HTML [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.

To get an object of this interface, call [getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) on a `<canvas>` element, supplying "webgl2" as the argument:

```js
const canvas = document.getElementById("myCanvas");
const gl = canvas.getContext("webgl2");
```

> [!NOTE]
> WebGL 2 is an extension to WebGL 1. The `WebGL2RenderingContext` interface implements all members of the [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md) interface. Some methods of the WebGL 1 context can accept additional values when used in a WebGL 2 context. You will find this info noted on the WebGL 1 reference pages.

The [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md) has more information, examples, and resources on how to get started with WebGL.

## Constants

See the [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md) page.

## State information

- [WebGL2RenderingContext.getIndexedParameter()](Web-API-WebGL2RenderingContext-getIndexedParameter--c73869f483.md)
  - : Returns the indexed value for the given `target`.

## Buffers

- [WebGL2RenderingContext.bufferData()](Web-API-WebGL2RenderingContext-bufferData--e1e76b7123.md)
  - : Initializes and creates the buffer object's data store.
- [WebGL2RenderingContext.bufferSubData()](Web-API-WebGL2RenderingContext-bufferSubData--3fd95c03f8.md)
  - : Updates a subset of a buffer object's data store.
- [WebGL2RenderingContext.copyBufferSubData()](Web-API-WebGL2RenderingContext-copyBufferSubData--c2eccccafb.md)
  - : Copies part of the data of a buffer to another buffer.
- [WebGL2RenderingContext.getBufferSubData()](Web-API-WebGL2RenderingContext-getBufferSubData--f5130b9756.md)
  - : Reads data from a buffer and writes them to an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) or [SharedArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md).

## Framebuffers

- [WebGL2RenderingContext.blitFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/blitFramebuffer)
  - : Transfers a block of pixels from the read framebuffer to the draw framebuffer.
- [WebGL2RenderingContext.framebufferTextureLayer()](Web-API-WebGL2RenderingContext-framebufferTextureLayer--a1103129c1.md)
  - : Attaches a single layer of a texture to a framebuffer.
- [WebGL2RenderingContext.invalidateFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/invalidateFramebuffer)
  - : Invalidates the contents of attachments in a framebuffer.
- [WebGL2RenderingContext.invalidateSubFramebuffer()](Web-API-WebGL2RenderingContext-invalidateSubFramebuffer--41bb3c5204.md)
  - : Invalidates portions of the contents of attachments in a framebuffer
- [WebGL2RenderingContext.readBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/readBuffer)
  - : Selects a color buffer as the source for pixels.

## Renderbuffers

- [WebGL2RenderingContext.getInternalformatParameter()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getInternalformatParameter)
  - : Returns information about implementation-dependent support for internal formats.
- [WebGL2RenderingContext.renderbufferStorageMultisample()](Web-API-WebGL2RenderingContext-renderbufferStorageMultisample--11d4f878c8.md)
  - : Creates and initializes a renderbuffer object's data store and allows specifying the number of samples to be used.

## Textures

- [WebGL2RenderingContext.texStorage2D()](Web-API-WebGL2RenderingContext-texStorage2D--861c9bcee7.md)
  - : Specifies all levels of two-dimensional texture storage.
- [WebGL2RenderingContext.texStorage3D()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/texStorage3D)
  - : Specifies all levels of a three-dimensional texture or two-dimensional array texture.
- [WebGL2RenderingContext.texImage3D()](Web-API-WebGL2RenderingContext-texImage3D--bb4867d209.md)
  - : Specifies a three-dimensional texture image.
- [WebGL2RenderingContext.texSubImage3D()](Web-API-WebGL2RenderingContext-texSubImage3D--eff92a1477.md)
  - : Specifies a sub-rectangle of the current 3D texture.
- [WebGL2RenderingContext.copyTexSubImage3D()](Web-API-WebGL2RenderingContext-copyTexSubImage3D--715b0d082c.md)
  - : Copies pixels from the current [`WebGLFramebuffer`](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer) into an existing 3D texture sub-image.
- [WebGL2RenderingContext.compressedTexImage3D](Web-API-WebGL2RenderingContext-compressedTexImage3D--0983fd7676.md)
  - : Specifies a three-dimensional texture image in a compressed format.
- [WebGL2RenderingContext.compressedTexSubImage3D()](Web-API-WebGL2RenderingContext-compressedTexSubImage3D--2cec285994.md)
  - : Specifies a three-dimensional sub-rectangle for a texture image in a compressed format.

## Programs and shaders

- [WebGL2RenderingContext.getFragDataLocation()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getFragDataLocation)
  - : Returns the binding of color numbers to user-defined varying out variables.

## Uniforms and attributes

- [`WebGL2RenderingContext.uniform[1234][uif][v]()`](Web-API-WebGL2RenderingContext-uniform--7cdb915e10.md)
  - : Methods specifying values of uniform variables.
- [WebGL2RenderingContext.uniformMatrix\[234\]x\[234\]fv()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/uniformMatrix)
  - : Methods specifying matrix values for uniform variables.
- [WebGL2RenderingContext.vertexAttribI4\[u\]i\[v\](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/)](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribI)
  - : Methods specifying integer values for generic vertex attributes.
- [WebGL2RenderingContext.vertexAttribIPointer()](Web-API-WebGL2RenderingContext-vertexAttribIPointer--85e0cbfc5a.md)
  - : Specifies integer data formats and locations of vertex attributes in a vertex attributes array.

## Color spaces

- [WebGL2RenderingContext.drawingBufferColorSpace](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawingBufferColorSpace)
  - : Specifies the color space of the WebGL drawing buffer.
- [WebGL2RenderingContext.unpackColorSpace](Web-API-WebGL2RenderingContext-unpackColorSpace--cf7fa78d24.md)
  - : Specifies the color space to convert to when importing textures.

## Drawing buffers

- [WebGL2RenderingContext.vertexAttribDivisor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/vertexAttribDivisor)
  - : Modifies the rate at which generic vertex attributes advance when rendering multiple instances of primitives with [gl.drawArraysInstanced()](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md) and [gl.drawElementsInstanced()](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md).
- [WebGL2RenderingContext.drawArraysInstanced()](Web-API-WebGL2RenderingContext-drawArraysInstanced--de3b14c0a1.md)
  - : Renders primitives from array data. In addition, it can execute multiple instances of the range of elements.
- [WebGL2RenderingContext.drawElementsInstanced()](Web-API-WebGL2RenderingContext-drawElementsInstanced--b8c64ec8cf.md)
  - : Renders primitives from array data. In addition, it can execute multiple instances of a set of elements.
- [WebGL2RenderingContext.drawRangeElements()](Web-API-WebGL2RenderingContext-drawRangeElements--a9788fe91d.md)
  - : Renders primitives from array data in a given range.
- [WebGL2RenderingContext.drawBuffers()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/drawBuffers)
  - : Specifies a list of color buffers to be drawn into.
- [WebGL2RenderingContext.clearBuffer\[fiuv\](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/)](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/clearBuffer)
  - : Clears buffers from the currently bound framebuffer.

## Query objects

Methods for working with [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery) objects.

- [WebGL2RenderingContext.createQuery()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/createQuery)
  - : Creates a new [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery) object.
- [WebGL2RenderingContext.deleteQuery()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/deleteQuery)
  - : Deletes a given [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery) object.
- [WebGL2RenderingContext.isQuery()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/isQuery)
  - : Returns `true` if a given object is a valid [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery) object.
- [WebGL2RenderingContext.beginQuery()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/beginQuery)
  - : Begins an asynchronous query.
- [WebGL2RenderingContext.endQuery()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/endQuery)
  - : Marks the end of an asynchronous query.
- [WebGL2RenderingContext.getQuery()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getQuery)
  - : Returns a [WebGLQuery](https://developer.mozilla.org/en-US/docs/Web/API/WebGLQuery) object for a given target.
- [WebGL2RenderingContext.getQueryParameter()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getQueryParameter)
  - : Returns information about a query.

## Sampler objects

- [WebGL2RenderingContext.createSampler()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/createSampler)
  - : Creates a new [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler) object.
- [WebGL2RenderingContext.deleteSampler()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/deleteSampler)
  - : Deletes a given [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler) object.
- [WebGL2RenderingContext.bindSampler()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindSampler)
  - : Binds a given [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler) to a texture unit.
- [WebGL2RenderingContext.isSampler()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/isSampler)
  - : Returns `true` if a given object is a valid [WebGLSampler](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSampler) object.
- [WebGL2RenderingContext.samplerParameter\[if\](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/)](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/samplerParameter)
  - : Sets sampler parameters.
- [WebGL2RenderingContext.getSamplerParameter()](Web-API-WebGL2RenderingContext-getSamplerParameter--0e042c41c2.md)
  - : Returns sampler parameter information.

## Sync objects

- [WebGL2RenderingContext.fenceSync()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/fenceSync)
  - : Creates a new [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object and inserts it into the GL command stream.
- [WebGL2RenderingContext.isSync()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/isSync)
  - : Returns `true` if the passed object is a valid [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object.
- [WebGL2RenderingContext.deleteSync()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/deleteSync)
  - : Deletes a given [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object.
- [WebGL2RenderingContext.clientWaitSync()](Web-API-WebGL2RenderingContext-clientWaitSync--43c62c2607.md)
  - : Blocks and waits for a [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object to become signaled or a given timeout to be passed.
- [WebGL2RenderingContext.waitSync()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/waitSync)
  - : Returns immediately, but waits on the GL server until the given [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object is signaled.
- [WebGL2RenderingContext.getSyncParameter()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getSyncParameter)
  - : Returns parameter information of a [WebGLSync](https://developer.mozilla.org/en-US/docs/Web/API/WebGLSync) object.

## Transform feedback

- [WebGL2RenderingContext.createTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/createTransformFeedback)
  - : Creates and initializes [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback) objects.
- [WebGL2RenderingContext.deleteTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/deleteTransformFeedback)
  - : Deletes a given [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback) object.
- [WebGL2RenderingContext.isTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/isTransformFeedback)
  - : Returns `true` if the passed object is a valid [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback) object.
- [WebGL2RenderingContext.bindTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindTransformFeedback)
  - : Binds a passed [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback) object to the current GL state.
- [WebGL2RenderingContext.beginTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/beginTransformFeedback)
  - : Starts a transform feedback operation.
- [WebGL2RenderingContext.endTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/endTransformFeedback)
  - : Ends a transform feedback operation.
- [WebGL2RenderingContext.transformFeedbackVaryings()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/transformFeedbackVaryings)
  - : Specifies values to record in [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback) buffers.
- [WebGL2RenderingContext.getTransformFeedbackVarying()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getTransformFeedbackVarying)
  - : Returns information about varying variables from [WebGLTransformFeedback](https://developer.mozilla.org/en-US/docs/Web/API/WebGLTransformFeedback) buffers.
- [WebGL2RenderingContext.pauseTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/pauseTransformFeedback)
  - : Pauses a transform feedback operation.
- [WebGL2RenderingContext.resumeTransformFeedback()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/resumeTransformFeedback)
  - : Resumes a transform feedback operation.

## Uniform buffer objects

- [WebGL2RenderingContext.bindBufferBase()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindBufferBase)
  - : Binds a given [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) to a given binding point (`target`) at a given `index`.
- [WebGL2RenderingContext.bindBufferRange()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindBufferRange)
  - : Binds a range of a given [WebGLBuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLBuffer) to a given binding point (`target`) at a given `index`.
- [WebGL2RenderingContext.getUniformIndices()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getUniformIndices)
  - : Retrieves the indices of a number of uniforms within a [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).
- [WebGL2RenderingContext.getActiveUniforms()](Web-API-WebGL2RenderingContext-getActiveUniforms--8359122705.md)
  - : Retrieves information about active uniforms within a [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).
- [WebGL2RenderingContext.getUniformBlockIndex()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getUniformBlockIndex)
  - : Retrieves the index of a uniform block within a [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).
- [WebGL2RenderingContext.getActiveUniformBlockParameter()](Web-API-WebGL2RenderingContext-getActiveUniformBlockParameter--a06482c12a.md)
  - : Retrieves information about an active uniform block within a [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).
- [WebGL2RenderingContext.getActiveUniformBlockName()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/getActiveUniformBlockName)
  - : Retrieves the name of the active uniform block at a given index within a [WebGLProgram](Web-API-WebGLProgram--b51e8f9713.md).
- [WebGL2RenderingContext.uniformBlockBinding()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/uniformBlockBinding)
  - : Assigns binding points for active uniform blocks.

## Vertex array objects

Methods for working with [WebGLVertexArrayObject](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject) (VAO) objects.

- [WebGL2RenderingContext.createVertexArray()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/createVertexArray)
  - : Creates a new [WebGLVertexArrayObject](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject).
- [WebGL2RenderingContext.deleteVertexArray()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/deleteVertexArray)
  - : Deletes a given [WebGLVertexArrayObject](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject).
- [WebGL2RenderingContext.isVertexArray()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/isVertexArray)
  - : Returns `true` if a given object is a valid [WebGLVertexArrayObject](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject).
- [WebGL2RenderingContext.bindVertexArray()](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext/bindVertexArray)
  - : Binds a given [WebGLVertexArrayObject](https://developer.mozilla.org/en-US/docs/Web/API/WebGLVertexArrayObject) to the buffer.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGL2RenderingContext)

## See also

- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
- [WebGLRenderingContext](Web-API-WebGLRenderingContext--f9f1ffcfc4.md)
