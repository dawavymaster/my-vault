---
title: 'MDN — GPURenderPassEncoder: setVertexBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setVertexBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a3fe87f251b0fed0e3a9f7b565ffe8a978600eba06cd080f523259bd14ab512c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 221
---

# MDN — GPURenderPassEncoder: setVertexBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setVertexBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/setvertexbuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/setvertexbuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPURenderPassEncoder.setVertexBuffer`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setVertexBuffer()`** method of the
[GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) interface sets or unsets the current [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) for the given slot that will provide vertex data for subsequent drawing commands.

## Syntax

```js-nolint
setVertexBuffer(slot, buffer, offset, size)
```

### Parameters

- `slot`
  - : A number referencing the vertex buffer slot to set the vertex buffer for.
- `buffer`
  - : A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) representing the buffer containing the vertex data to use for subsequent drawing commands, or `null`, in which case any previously-set buffer in the given slot is unset.
- `offset` *[optional]*
  - : A number representing the offset, in bytes, into `buffer` where the vertex data begins. If omitted, `offset` defaults to 0.
- `size` *[optional]*
  - : A number representing the size, in bytes, of the vertex data contained in `buffer`. If omitted, `size` defaults to the `buffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size) - `offset`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`setVertexBuffer()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) becomes invalid:

- `buffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) contains the `GPUBufferUsage.VERTEX` flag.
- `slot` is less than the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxVertexBuffers` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- `offset` + `size` is less than or equal to the `buffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size).
- `offset` is a multiple of 4.

## Examples

### Set vertex buffer

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), several commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md). Most of these commands originate from the `GPURenderPassEncoder` created via [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md). `setVertexBuffer()` is used as appropriate to set the source of vertex data.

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

### Unset vertex buffer

```js
// Set vertex buffer in slot 0
passEncoder.setVertexBuffer(0, vertexBuffer);

// Later, unset vertex buffer in slot 0
passEncoder.setVertexBuffer(0, null);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setVertexBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setVertexBuffer)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
