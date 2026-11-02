---
title: MDN — GPUCommandEncoder
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6b582b27454840644aa279835e8b77a864313ad5e7ef6c58e6b2d133dd282df6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 299
---

# MDN — GPUCommandEncoder

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUCommandEncoder: beginComputePass() method](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUCommandEncoder: copyBufferToBuffer() method](Web-API-GPUCommandEncoder-copyBufferToBuffer--00a50ae22e.md) · [GPUCommandEncoder: copyBufferToTexture() method](Web-API-GPUCommandEncoder-copyBufferToTexture--5047fd12ac.md) · [GPUCommandEncoder: copyTextureToBuffer() method](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUCommandEncoder`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUCommandEncoder`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) represents an encoder that collects a sequence of GPU commands to be issued to the GPU.

A `GPUCommandEncoder` object instance is created via the [GPUDevice.createCommandEncoder()](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createCommandEncoder) property.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder)

## Instance properties

- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

## Instance methods

- [beginComputePass()](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md)
  - : Starts encoding a compute pass, returning a [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) that can be used to control computation.
- [beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md)
  - : Starts encoding a render pass, returning a [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) that can be used to control rendering.
- [clearBuffer()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/clearBuffer)
  - : Encodes a command that fills a region of a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) with zeroes.
- [copyBufferToBuffer()](Web-API-GPUCommandEncoder-copyBufferToBuffer--00a50ae22e.md)
  - : Encodes a command that copies data from one [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) to another.
- [copyBufferToTexture()](Web-API-GPUCommandEncoder-copyBufferToTexture--5047fd12ac.md)
  - : Encodes a command that copies data from a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) to a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).
- [copyTextureToBuffer()](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md)
  - : Encodes a command that copies data from a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) to a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).
- [copyTextureToTexture()](Web-API-GPUCommandEncoder-copyTextureToTexture--a79ce8990b.md)
  - : Encodes a command that copies data from one [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) to another.
- [finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/finish)
  - : Completes recording of the command sequence encoded on this `GPUCommandEncoder`, returning a corresponding [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer).

- [insertDebugMarker()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/insertDebugMarker)
  - : Marks a specific point in a series of encoded commands with a label.
- [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/popDebugGroup)
  - : Ends a debug group, which is begun with a [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/pushDebugGroup) call.
- [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/pushDebugGroup)
  - : Begins a debug group, which is marked with a specified label, and will contain all subsequent encoded commands up until a [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/popDebugGroup) method is invoked.

- [resolveQuerySet()](Web-API-GPUCommandEncoder-resolveQuerySet--7652c1c729.md)
  - : Encodes a command that resolves a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md), copying the results into a specified [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).
- [writeTimestamp()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/writeTimestamp) [Upstream template: non-standard_inline] *[deprecated]*
  - : Encodes a command that writes a timestamp into a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) once the previous commands recorded into the same queued [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) have been executed by the GPU.

## Examples

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), several commands are recorded via a `GPUCommandEncoder`:

```js
// …

// Create GPUCommandEncoder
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

// Draw a triangle

passEncoder.setPipeline(renderPipeline);
passEncoder.setVertexBuffer(0, vertexBuffer);
passEncoder.draw(3);

// End the render pass

passEncoder.end();

// …
```

The commands encoded by the `GPUCommandEncoder` are recorded into a [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) using the [GPUCommandEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/finish) method. The command buffer is then passed into the queue via a [submit()](Web-API-GPUQueue-submit--b4655a525c.md) call, ready to be processed by the GPU.

```js
device.queue.submit([commandEncoder.finish()]);
```

> [!NOTE]
> Study the [WebGPU samples](https://webgpu.github.io/webgpu-samples/) to find more command encoding examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
