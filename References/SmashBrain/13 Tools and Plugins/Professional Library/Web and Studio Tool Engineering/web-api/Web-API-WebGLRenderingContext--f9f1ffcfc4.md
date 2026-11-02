---
title: MDN — WebGLRenderingContext
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 08cbd29a641bb26c59622920b96d21ce59e989786e75e55f7c9ec12eed937e94
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1220
---

# MDN — WebGLRenderingContext

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLCanvasElement: getContext() method](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) · [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md) · [WebGLRenderingContext: bindBuffer() method](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md) · [WebGLRenderingContext: bindFramebuffer() method](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md) · [WebGLRenderingContext: blendEquation() method](Web-API-WebGLRenderingContext-blendEquation--794ee1506f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webglrenderingcontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WebGLRenderingContext`

## Reference text

*[worker availability: see upstream page]*

The **`WebGLRenderingContext`** interface provides an interface to the OpenGL ES 2.0 graphics rendering context for the drawing surface of an HTML [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.

To get an access to a WebGL context for 2D and/or 3D graphics rendering, call [getContext()](Web-API-HTMLCanvasElement-getContext--58ccb31395.md) on a `<canvas>` element, supplying "webgl" as the argument:

```js
const canvas = document.getElementById("myCanvas");
const gl = canvas.getContext("webgl");
```

Once you have the WebGL rendering context for a canvas, you can render within it. The [WebGL tutorial](Web-API-WebGL_API-Tutorial--ff47e13056.md) has more information, examples, and resources on how to get started with WebGL.

If you require a WebGL 2.0 context, see [WebGL2RenderingContext](Web-API-WebGL2RenderingContext--17c46985b8.md); this supplies access to an implementation of OpenGL ES 3.0 graphics.

## Constants

See the [WebGL constants](Web-API-WebGL_API-Constants--c2c44f0600.md) page.

## The WebGL context

The following properties and methods provide general information and functionality to deal with the WebGL context:

- [WebGLRenderingContext.canvas](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/canvas) *[read-only]*
  - : A back-reference to the [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md). Might be [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) if it is not associated with a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.
- [WebGLRenderingContext.drawingBufferWidth](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawingBufferWidth) *[read-only]*
  - : The width of the current drawing buffer. Should match the width of the canvas element associated with this context.
- [WebGLRenderingContext.drawingBufferHeight](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawingBufferHeight) *[read-only]*
  - : The height of the current drawing buffer. Should match the height of the canvas element associated with this context.
- [WebGLRenderingContext.getContextAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getContextAttributes)
  - : Returns a `WebGLContextAttributes` object that contains the actual context parameters. Might return [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md), if the context is lost.
- [WebGLRenderingContext.isContextLost()](Web-API-WebGLRenderingContext-isContextLost--66bbd316a4.md)
  - : Returns `true` if the context is lost, otherwise returns `false`.
- [WebGLRenderingContext.makeXRCompatible()](Web-API-WebGLRenderingContext-makeXRCompatible--1da99b7ca4.md)
  - : Ensures the context is compatible with the user's XR hardware, re-creating the context if necessary with a new configuration to do so. This can be used to start an application using standard 2D presentation, then transition to using a VR or AR mode later.

## Viewing and clipping

- [WebGLRenderingContext.scissor()](Web-API-WebGLRenderingContext-scissor--ddb6412538.md)
  - : Defines the scissor box.
- [WebGLRenderingContext.viewport()](Web-API-WebGLRenderingContext-viewport--e13ceca3d2.md)
  - : Sets the viewport.

## State information

- [WebGLRenderingContext.activeTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/activeTexture)
  - : Selects the active texture unit.
- [WebGLRenderingContext.blendColor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/blendColor)
  - : Sets the source and destination blending factors.
- [WebGLRenderingContext.blendEquation()](Web-API-WebGLRenderingContext-blendEquation--794ee1506f.md)
  - : Sets both the RGB blend equation and alpha blend equation to a single equation.
- [WebGLRenderingContext.blendEquationSeparate()](Web-API-WebGLRenderingContext-blendEquationSeparate--89e032bb6d.md)
  - : Sets the RGB blend equation and alpha blend equation separately.
- [WebGLRenderingContext.blendFunc()](Web-API-WebGLRenderingContext-blendFunc--a4c9ed55c4.md)
  - : Defines which function is used for blending pixel arithmetic.
- [WebGLRenderingContext.blendFuncSeparate()](Web-API-WebGLRenderingContext-blendFuncSeparate--665e650632.md)
  - : Defines which function is used for blending pixel arithmetic for RGB and alpha components separately.
- [WebGLRenderingContext.clearColor()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clearColor)
  - : Specifies the color values used when clearing color buffers.
- [WebGLRenderingContext.clearDepth()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clearDepth)
  - : Specifies the depth value used when clearing the depth buffer.
- [WebGLRenderingContext.clearStencil()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clearStencil)
  - : Specifies the stencil value used when clearing the stencil buffer.
- [WebGLRenderingContext.colorMask()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/colorMask)
  - : Sets which color components to enable or to disable when drawing or rendering to a [WebGLFramebuffer](https://developer.mozilla.org/en-US/docs/Web/API/WebGLFramebuffer).
- [WebGLRenderingContext.cullFace()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/cullFace)
  - : Specifies whether or not front- and/or back-facing polygons can be culled.
- [WebGLRenderingContext.depthFunc()](Web-API-WebGLRenderingContext-depthFunc--ab88ad6ef1.md)
  - : Specifies a function that compares incoming pixel depth to the current depth buffer value.
- [WebGLRenderingContext.depthMask()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/depthMask)
  - : Sets whether writing into the depth buffer is enabled or disabled.
- [WebGLRenderingContext.depthRange()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/depthRange)
  - : Specifies the depth range mapping from normalized device coordinates to window or viewport coordinates.
- [WebGLRenderingContext.disable()](Web-API-WebGLRenderingContext-disable--0318c31da4.md)
  - : Disables specific WebGL capabilities for this context.
- [WebGLRenderingContext.enable()](Web-API-WebGLRenderingContext-enable--ef5a106c43.md)
  - : Enables specific WebGL capabilities for this context.
- [WebGLRenderingContext.frontFace()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/frontFace)
  - : Specifies whether polygons are front- or back-facing by setting a winding orientation.
- [WebGLRenderingContext.getParameter()](Web-API-WebGLRenderingContext-getParameter--3e7ff6bd90.md)
  - : Returns a value for the passed parameter name.
- [WebGLRenderingContext.getError()](Web-API-WebGLRenderingContext-getError--4c49d9ade0.md)
  - : Returns error information.
- [WebGLRenderingContext.hint()](Web-API-WebGLRenderingContext-hint--4bf4f7e7da.md)
  - : Specifies hints for certain behaviors. The interpretation of these hints depend on the implementation.
- [WebGLRenderingContext.isEnabled()](Web-API-WebGLRenderingContext-isEnabled--715099f855.md)
  - : Tests whether a specific WebGL capability is enabled or not for this context.
- [WebGLRenderingContext.lineWidth()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/lineWidth)
  - : Sets the line width of rasterized lines.
- [WebGLRenderingContext.pixelStorei()](Web-API-WebGLRenderingContext-pixelStorei--75c90069ec.md)
  - : Specifies the pixel storage modes
- [WebGLRenderingContext.polygonOffset()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/polygonOffset)
  - : Specifies the scale factors and units to calculate depth values.
- [WebGLRenderingContext.sampleCoverage()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/sampleCoverage)
  - : Specifies multi-sample coverage parameters for anti-aliasing effects.
- [WebGLRenderingContext.stencilFunc()](Web-API-WebGLRenderingContext-stencilFunc--3a70fac5ba.md)
  - : Sets both the front and back function and reference value for stencil testing.
- [WebGLRenderingContext.stencilFuncSeparate()](Web-API-WebGLRenderingContext-stencilFuncSeparate--54164ea521.md)
  - : Sets the front and/or back function and reference value for stencil testing.
- [WebGLRenderingContext.stencilMask()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMask)
  - : Controls enabling and disabling of both the front and back writing of individual bits in the stencil planes.
- [WebGLRenderingContext.stencilMaskSeparate()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/stencilMaskSeparate)
  - : Controls enabling and disabling of front and/or back writing of individual bits in the stencil planes.
- [WebGLRenderingContext.stencilOp()](Web-API-WebGLRenderingContext-stencilOp--21a79f0b84.md)
  - : Sets both the front and back-facing stencil test actions.
- [WebGLRenderingContext.stencilOpSeparate()](Web-API-WebGLRenderingContext-stencilOpSeparate--1fcc957737.md)
  - : Sets the front and/or back-facing stencil test actions.

## Buffers

- [WebGLRenderingContext.bindBuffer()](Web-API-WebGLRenderingContext-bindBuffer--ddb3198389.md)
  - : Binds a `WebGLBuffer` object to a given target.
- [WebGLRenderingContext.bufferData()](Web-API-WebGLRenderingContext-bufferData--98fb6932fb.md)
  - : Updates buffer data.
- [WebGLRenderingContext.bufferSubData()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bufferSubData)
  - : Updates buffer data starting at a passed offset.
- [WebGLRenderingContext.createBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createBuffer)
  - : Creates a `WebGLBuffer` object.
- [WebGLRenderingContext.deleteBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteBuffer)
  - : Deletes a `WebGLBuffer` object.
- [WebGLRenderingContext.getBufferParameter()](Web-API-WebGLRenderingContext-getBufferParameter--6483fa5b4f.md)
  - : Returns information about the buffer.
- [WebGLRenderingContext.isBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isBuffer)
  - : Returns a Boolean indicating if the passed buffer is valid.

## Framebuffers

- [WebGLRenderingContext.bindFramebuffer()](Web-API-WebGLRenderingContext-bindFramebuffer--d9c440f911.md)
  - : Binds a `WebGLFrameBuffer` object to a given target.
- [WebGLRenderingContext.checkFramebufferStatus()](Web-API-WebGLRenderingContext-checkFramebufferStatus--0b52c4bfea.md)
  - : Returns the status of the framebuffer.
- [WebGLRenderingContext.createFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createFramebuffer)
  - : Creates a `WebGLFrameBuffer` object.
- [WebGLRenderingContext.deleteFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteFramebuffer)
  - : Deletes a `WebGLFrameBuffer` object.
- [WebGLRenderingContext.framebufferRenderbuffer()](Web-API-WebGLRenderingContext-framebufferRenderbuffer--dd19e93eb9.md)
  - : Attaches a `WebGLRenderingBuffer` object to a `WebGLFrameBuffer` object.
- [WebGLRenderingContext.framebufferTexture2D()](Web-API-WebGLRenderingContext-framebufferTexture2D--b762b99c7b.md)
  - : Attaches a textures image to a `WebGLFrameBuffer` object.
- [WebGLRenderingContext.getFramebufferAttachmentParameter()](Web-API-WebGLRenderingContext-getFramebufferAttachmentParameter--ed5efaa971.md)
  - : Returns information about the framebuffer.
- [WebGLRenderingContext.isFramebuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isFramebuffer)
  - : Returns a Boolean indicating if the passed `WebGLFrameBuffer` object is valid.
- [WebGLRenderingContext.readPixels()](Web-API-WebGLRenderingContext-readPixels--db2c183087.md)
  - : Reads a block of pixels from the `WebGLFrameBuffer`.

## Renderbuffers

- [WebGLRenderingContext.bindRenderbuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindRenderbuffer)
  - : Binds a `WebGLRenderBuffer` object to a given target.
- [WebGLRenderingContext.createRenderbuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createRenderbuffer)
  - : Creates a `WebGLRenderBuffer` object.
- [WebGLRenderingContext.deleteRenderbuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteRenderbuffer)
  - : Deletes a `WebGLRenderBuffer` object.
- [WebGLRenderingContext.getRenderbufferParameter()](Web-API-WebGLRenderingContext-getRenderbufferParameter--3afdec23a8.md)
  - : Returns information about the renderbuffer.
- [WebGLRenderingContext.isRenderbuffer()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isRenderbuffer)
  - : Returns a Boolean indicating if the passed `WebGLRenderingBuffer` is valid.
- [WebGLRenderingContext.renderbufferStorage()](Web-API-WebGLRenderingContext-renderbufferStorage--729fed6f90.md)
  - : Creates a renderbuffer data store.

## Textures

- [WebGLRenderingContext.bindTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindTexture)
  - : Binds a `WebGLTexture` object to a given target.
- [WebGLRenderingContext.compressedTexImage2D()](Web-API-WebGLRenderingContext-compressedTexImage2D--d5c1c7ed1a.md)
  - : Specifies a 2D texture image in a compressed format.
- [WebGLRenderingContext.compressedTexSubImage2D()](Web-API-WebGLRenderingContext-compressedTexSubImage2D--2ce4ac1c8c.md)
  - : Specifies a 2D texture sub-image in a compressed format.
- [WebGLRenderingContext.copyTexImage2D()](Web-API-WebGLRenderingContext-copyTexImage2D--bfb982a7ea.md)
  - : Copies a 2D texture image.
- [WebGLRenderingContext.copyTexSubImage2D()](Web-API-WebGLRenderingContext-copyTexSubImage2D--e7ffcbb5a7.md)
  - : Copies a 2D texture sub-image.
- [WebGLRenderingContext.createTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createTexture)
  - : Creates a `WebGLTexture` object.
- [WebGLRenderingContext.deleteTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteTexture)
  - : Deletes a `WebGLTexture` object.
- [WebGLRenderingContext.generateMipmap()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/generateMipmap)
  - : Generates a set of mipmaps for a `WebGLTexture` object.
- [WebGLRenderingContext.getTexParameter()](Web-API-WebGLRenderingContext-getTexParameter--812532e4f3.md)
  - : Returns information about the texture.
- [WebGLRenderingContext.isTexture()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isTexture)
  - : Returns a Boolean indicating if the passed `WebGLTexture` is valid.
- [WebGLRenderingContext.texImage2D()](Web-API-WebGLRenderingContext-texImage2D--e960a97599.md)
  - : Specifies a 2D texture image.
- [WebGLRenderingContext.texSubImage2D()](Web-API-WebGLRenderingContext-texSubImage2D--756cfc8b3d.md)
  - : Updates a sub-rectangle of the current `WebGLTexture`.
- [WebGLRenderingContext.texParameterf()](Web-API-WebGLRenderingContext-texParameter--140c6a5dec.md)
  - : Sets texture parameters.
- [WebGLRenderingContext.texParameteri()](Web-API-WebGLRenderingContext-texParameter--140c6a5dec.md)
  - : Sets texture parameters.

## Programs and shaders

- [WebGLRenderingContext.attachShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/attachShader)
  - : Attaches a `WebGLShader` to a `WebGLProgram`.
- [WebGLRenderingContext.bindAttribLocation()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/bindAttribLocation)
  - : Binds a generic vertex index to a named attribute variable.
- [WebGLRenderingContext.compileShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/compileShader)
  - : Compiles a `WebGLShader`.
- [WebGLRenderingContext.createProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createProgram)
  - : Creates a `WebGLProgram`.
- [WebGLRenderingContext.createShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/createShader)
  - : Creates a `WebGLShader`.
- [WebGLRenderingContext.deleteProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteProgram)
  - : Deletes a `WebGLProgram`.
- [WebGLRenderingContext.deleteShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/deleteShader)
  - : Deletes a `WebGLShader`.
- [WebGLRenderingContext.detachShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/detachShader)
  - : Detaches a `WebGLShader`.
- [WebGLRenderingContext.getAttachedShaders()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getAttachedShaders)
  - : Returns a list of `WebGLShader` objects attached to a `WebGLProgram`.
- [WebGLRenderingContext.getProgramParameter()](Web-API-WebGLRenderingContext-getProgramParameter--a4c8fa533d.md)
  - : Returns information about the program.
- [WebGLRenderingContext.getProgramInfoLog()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getProgramInfoLog)
  - : Returns the information log for a `WebGLProgram` object.
- [WebGLRenderingContext.getShaderParameter()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderParameter)
  - : Returns information about the shader.
- [WebGLRenderingContext.getShaderPrecisionFormat()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderPrecisionFormat)
  - : Returns a `WebGLShaderPrecisionFormat` object describing the precision for the numeric format of the shader.
- [WebGLRenderingContext.getShaderInfoLog()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderInfoLog)
  - : Returns the information log for a `WebGLShader` object.
- [WebGLRenderingContext.getShaderSource()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getShaderSource)
  - : Returns the source code of a `WebGLShader` as a string.
- [WebGLRenderingContext.isProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isProgram)
  - : Returns a Boolean indicating if the passed `WebGLProgram` is valid.
- [WebGLRenderingContext.isShader()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/isShader)
  - : Returns a Boolean indicating if the passed `WebGLShader` is valid.
- [WebGLRenderingContext.linkProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/linkProgram)
  - : Links the passed `WebGLProgram` object.
- [WebGLRenderingContext.shaderSource()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/shaderSource)
  - : Sets the source code in a `WebGLShader`.
- [WebGLRenderingContext.useProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/useProgram)
  - : Uses the specified `WebGLProgram` as part the current rendering state.
- [WebGLRenderingContext.validateProgram()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/validateProgram)
  - : Validates a `WebGLProgram`.

## Uniforms and attributes

- [WebGLRenderingContext.disableVertexAttribArray()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/disableVertexAttribArray)
  - : Disables a vertex attribute array at a given position.
- [WebGLRenderingContext.enableVertexAttribArray()](Web-API-WebGLRenderingContext-enableVertexAttribArray--6b9bb144b4.md)
  - : Enables a vertex attribute array at a given position.
- [WebGLRenderingContext.getActiveAttrib()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getActiveAttrib)
  - : Returns information about an active attribute variable.
- [WebGLRenderingContext.getActiveUniform()](Web-API-WebGLRenderingContext-getActiveUniform--c1ade01c23.md)
  - : Returns information about an active uniform variable.
- [WebGLRenderingContext.getAttribLocation()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getAttribLocation)
  - : Returns the location of an attribute variable.
- [WebGLRenderingContext.getUniform()](Web-API-WebGLRenderingContext-getUniform--886a4a2cc7.md)
  - : Returns the value of a uniform variable at a given location.
- [WebGLRenderingContext.getUniformLocation()](Web-API-WebGLRenderingContext-getUniformLocation--325fe314cd.md)
  - : Returns the location of a uniform variable.
- [WebGLRenderingContext.getVertexAttrib()](Web-API-WebGLRenderingContext-getVertexAttrib--b1722774b6.md)
  - : Returns information about a vertex attribute at a given position.
- [WebGLRenderingContext.getVertexAttribOffset()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getVertexAttribOffset)
  - : Returns the address of a given vertex attribute.
- [`WebGLRenderingContext.uniform[1234][fi][v]()`](Web-API-WebGLRenderingContext-uniform--aac41a67b8.md)
  - : Specifies a value for a uniform variable.
- [WebGLRenderingContext.uniformMatrix\[234\]fv()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/uniformMatrix)
  - : Specifies a matrix value for a uniform variable.
- [WebGLRenderingContext.vertexAttrib\[1234\]f\[v\](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/)](Web-API-WebGLRenderingContext-vertexAttrib--3778d5ab18.md)
  - : Specifies a value for a generic vertex attribute.
- [WebGLRenderingContext.vertexAttribPointer()](Web-API-WebGLRenderingContext-vertexAttribPointer--6b495bc967.md)
  - : Specifies the data formats and locations of vertex attributes in a vertex attributes array.

## Drawing buffers

- [WebGLRenderingContext.clear()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/clear)
  - : Clears specified buffers to preset values.
- [WebGLRenderingContext.drawArrays()](Web-API-WebGLRenderingContext-drawArrays--92a2ec9322.md)
  - : Renders primitives from array data.
- [WebGLRenderingContext.drawElements()](Web-API-WebGLRenderingContext-drawElements--6cad73e677.md)
  - : Renders primitives from element array data.
- [WebGLRenderingContext.finish()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/finish)
  - : Blocks execution until all previously called commands are finished.
- [WebGLRenderingContext.flush()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/flush)
  - : Empties different buffer commands, causing all commands to be executed as quickly as possible.

## Color spaces

- [WebGLRenderingContext.drawingBufferColorSpace](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/drawingBufferColorSpace)
  - : Specifies the color space of the WebGL drawing buffer.
- [WebGLRenderingContext.unpackColorSpace](Web-API-WebGLRenderingContext-unpackColorSpace--984b38164f.md)
  - : Specifies the color space to convert to when importing textures.

## Working with extensions

These methods manage WebGL extensions:

- [WebGLRenderingContext.getSupportedExtensions()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getSupportedExtensions)
  - : Returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of strings containing all the supported WebGL extensions.
- [WebGLRenderingContext.getExtension()](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext/getExtension)
  - : Returns an extension object.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebGLRenderingContext)

## See also

- [HTMLCanvasElement](Web-API-HTMLCanvasElement--11b3b2db7c.md)
