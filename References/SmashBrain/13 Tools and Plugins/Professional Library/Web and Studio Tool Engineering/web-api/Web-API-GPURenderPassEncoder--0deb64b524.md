---
title: MDN — GPURenderPassEncoder
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9d4bee9a4ae98f3360f4a09a876cc16b5950401cf88ef26c9dcc3bab458615f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 542
---

# MDN — GPURenderPassEncoder

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUDevice: createRenderPipeline() method](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) · [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) · [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPURenderPassEncoder`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPURenderPassEncoder`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) encodes commands related to controlling the vertex and fragment shader stages, as issued by a [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline). It forms part of the overall encoding activity of a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md).

A render pipeline renders graphics to [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) attachments, typically intended for display in a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element, but it could also render to textures used for other purposes that never appear onscreen. It has two main stages:

- A vertex stage, in which a vertex shader takes positioning data fed into the GPU and uses it to position a series of vertices in 3D space by applying specified effects like rotation, translation, or perspective. The vertices are then assembled into primitives such as triangles (the basic building block of rendered graphics) and rasterized by the GPU to figure out what pixels each one should cover on the drawing canvas.

- A fragment stage, in which a fragment shader computes the color for each pixel covered by the primitives produced by the vertex shader. These computations frequently use inputs such as images (in the form of textures) that provide surface details and the position and color of virtual lights.

A `GPURenderPassEncoder` object instance is created via the [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) property.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder)

## Instance properties

- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

## Instance methods

- [beginOcclusionQuery()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/beginOcclusionQuery)
  - : Begins an occlusion query at the specified index of the relevant [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) (provided as the value of the `occlusionQuerySet` descriptor property when invoking [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) to run the render pass).
- [draw()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/draw)
  - : Draw primitives based on the vertex buffers provided by [setVertexBuffer()](Web-API-GPURenderPassEncoder-setVertexBuffer--ae80d69dfe.md).
- [drawIndexed()](Web-API-GPURenderPassEncoder-drawIndexed--877297c430.md)
  - : Draw indexed primitives based on the vertex and index buffers provided by [setVertexBuffer()](Web-API-GPURenderPassEncoder-setVertexBuffer--ae80d69dfe.md) and [setIndexBuffer()](Web-API-GPURenderPassEncoder-setIndexBuffer--cb9637d1dd.md)
- [drawIndirect()](Web-API-GPURenderPassEncoder-drawIndirect--176c4363ec.md)
  - : Draw primitives using parameters read from a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).
- [drawIndexedIndirect()](Web-API-GPURenderPassEncoder-drawIndexedIndirect--1edfb53d5e.md)
  - : Draw indexed primitives using parameters read from a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).

- [end()](Web-API-GPURenderPassEncoder-end--2db219765f.md)
  - : Completes recording of the current render pass command sequence.
- [endOcclusionQuery()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/endOcclusionQuery)
  - : Ends an active occlusion query previously started with [beginOcclusionQuery()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/beginOcclusionQuery).
- [executeBundles()](Web-API-GPURenderPassEncoder-executeBundles--6e9f3ba423.md)
  - : Executes commands previously recorded into the referenced [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md)s, as part of this render pass.
- [insertDebugMarker()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/insertDebugMarker)
  - : Marks a specific point in a series of encoded commands with a label.
- [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/popDebugGroup)
  - : Ends a debug group, which is begun with a [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/pushDebugGroup) call.
- [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/pushDebugGroup)
  - : Begins a debug group, which is marked with a specified label, and will contain all subsequent encoded commands up until a [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/popDebugGroup) method is invoked.
- [setBindGroup()](Web-API-GPURenderPassEncoder-setBindGroup--dd3663991c.md)
  - : Sets the [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) to use for subsequent render commands, for a given index.
- [setBlendConstant()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setBlendConstant)
  - : Sets the constant blend color and alpha values used with `"constant"` and `"one-minus-constant"` blend factors (as set in the descriptor of the [GPUDevice.createRenderPipeline()](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) method, in the `blend` property).

- [setIndexBuffer()](Web-API-GPURenderPassEncoder-setIndexBuffer--cb9637d1dd.md)
  - : Sets the current [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) that will provide index data for subsequent drawing commands.

- [setPipeline()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setPipeline)
  - : Sets the [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline) to use for this render pass.
- [setScissorRect()](Web-API-GPURenderPassEncoder-setScissorRect--e32231837d.md)
  - : Sets the scissor rectangle used during the rasterization stage. After transformation into viewport coordinates any fragments that fall outside the scissor rectangle will be discarded.
- [setStencilReference()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setStencilReference)
  - : Sets the stencil reference value using during stencil tests with the `"replace"` stencil operation (as set in the descriptor of the [GPUDevice.createRenderPipeline()](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) method, in the properties defining the various stencil operations).

- [setVertexBuffer()](Web-API-GPURenderPassEncoder-setVertexBuffer--ae80d69dfe.md)
  - : Sets or unsets the current [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) that will provide vertex data for subsequent drawing commands.
- [setViewport()](Web-API-GPURenderPassEncoder-setViewport--eb275f4ab4.md)
  - : Sets the viewport used during the rasterization stage to linearly map from normalized device coordinates to viewport coordinates.

## Examples

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), several commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md). Most of these commands originate from the `GPURenderPassEncoder` created via [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md).

```js
// …

const renderPipeline = device.createRenderPipeline(pipelineDescriptor);

// Create GPUCommandEncoder to issue commands to the GPU
// Note: render pass descriptor, command encoder, etc. are destroyed after use, fresh one needed for each frame.
const commandEncoder = device.createCommandEncoder();

// Create GPURenderPassDescriptor to tell WebGPU which texture to draw into, then initiate render pass
const renderPassDescriptor = {
  colorAttachments: [
    {
      clearValue: clearColor,
      loadOp: "clear",
      storeOp: "store",
      view: context.getCurrentTexture().createView(),
    },
  ],
};

const passEncoder = commandEncoder.beginRenderPass(renderPassDescriptor);

// Draw the triangle
passEncoder.setPipeline(renderPipeline);
passEncoder.setVertexBuffer(0, vertexBuffer);
passEncoder.draw(3);

// End the render pass
passEncoder.end();

// End frame by passing array of command buffers to command queue for execution
device.queue.submit([commandEncoder.finish()]);

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
