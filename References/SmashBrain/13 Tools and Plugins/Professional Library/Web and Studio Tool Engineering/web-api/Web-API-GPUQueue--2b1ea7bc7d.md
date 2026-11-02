---
title: MDN — GPUQueue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46cffb4e56e4f1f5cf25bdd5cdc20e7c9b1120a3ac3a9b5077c055ddb9c2fae2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 241
---

# MDN — GPUQueue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUQueue: copyExternalImageToTexture() method](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md) · [GPUQueue: onSubmittedWorkDone() method](Web-API-GPUQueue-onSubmittedWorkDone--6165520761.md) · [GPUQueue: submit() method](Web-API-GPUQueue-submit--b4655a525c.md) · [GPUQueue: writeBuffer() method](Web-API-GPUQueue-writeBuffer--844adf3513.md) · [GPUQueue: writeTexture() method](Web-API-GPUQueue-writeTexture--11c666b78d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUQueue`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUQueue`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) controls execution of encoded commands on the GPU.

A device's primary queue is accessed via the [GPUDevice.queue](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/queue) property.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue)

## Instance properties

- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

## Instance methods

- [copyExternalImageToTexture()](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md)
  - : Copies a snapshot taken from a source image, video, or canvas into a given [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).
- [onSubmittedWorkDone()](Web-API-GPUQueue-onSubmittedWorkDone--6165520761.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when all the work submitted to the GPU via this `GPUQueue` at the point the method is called has been processed.
- [submit()](Web-API-GPUQueue-submit--b4655a525c.md)
  - : Schedules the execution of command buffers represented by one or more [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) objects by the GPU.
- [writeBuffer()](Web-API-GPUQueue-writeBuffer--844adf3513.md)
  - : Writes a provided data source into a given [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).
- [writeTexture()](Web-API-GPUQueue-writeTexture--11c666b78d.md)
  - : Writes a provided data source into a given [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).

## Examples

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), we define some vertex data in a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) that we'll use to draw a triangle:

```js
const vertices = new Float32Array([
  0.0, 0.6, 0, 1, 1, 0, 0, 1, -0.5, -0.6, 0, 1, 0, 1, 0, 1, 0.5, -0.6, 0, 1, 0,
  0, 1, 1,
]);
```

To use this data in a render pipeline, we need to put it into a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md). First we'll create the buffer:

```js
const vertexBuffer = device.createBuffer({
  size: vertices.byteLength, // make it big enough to store vertices in
  usage: GPUBufferUsage.VERTEX | GPUBufferUsage.COPY_DST,
});
```

To get the data into the buffer we can use the [writeBuffer()](Web-API-GPUQueue-writeBuffer--844adf3513.md) function, which lets the user agent determine most efficient way to copy the data over:

```js
device.queue.writeBuffer(vertexBuffer, 0, vertices, 0, vertices.length);
```

Later on, a set of commands is encoded into a [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) using the [GPUCommandEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/finish) method. The command buffer is then passed into the queue via a [submit()](Web-API-GPUQueue-submit--b4655a525c.md) call, ready to be processed by the GPU.

```js
device.queue.submit([commandEncoder.finish()]);
```

> [!NOTE]
> Study the [WebGPU samples](https://webgpu.github.io/webgpu-samples/) to find more queue examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
