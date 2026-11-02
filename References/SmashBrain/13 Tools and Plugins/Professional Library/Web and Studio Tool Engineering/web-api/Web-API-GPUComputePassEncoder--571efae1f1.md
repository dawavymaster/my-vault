---
title: MDN — GPUComputePassEncoder
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6128e3d65cf0c51a3d471bb367bebdc81e8e82bf8b9f8f24737b70852c735dd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — GPUComputePassEncoder

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUCommandEncoder: beginComputePass() method](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md) · [GPUComputePassEncoder: dispatchWorkgroups() method](Web-API-GPUComputePassEncoder-dispatchWorkgroups--bf60985336.md) · [GPUComputePassEncoder: dispatchWorkgroupsIndirect() method](Web-API-GPUComputePassEncoder-dispatchWorkgroupsIndirect--9ef38ab072.md) · [GPUComputePassEncoder: setBindGroup() method](Web-API-GPUComputePassEncoder-setBindGroup--d78b2a412c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUComputePassEncoder`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUComputePassEncoder`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) encodes commands related to controlling the compute shader stage, as issued by a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline). It forms part of the overall encoding activity of a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md).

A compute pipeline contains a single compute stage in which a compute shader takes general data, processes it in parallel across a specified number of workgroups, then returns the result in one or more buffers.

A `GPUComputePassEncoder` object instance is created via the [GPUCommandEncoder.beginComputePass()](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md) property.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder)

## Instance properties

- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

## Instance methods

- [dispatchWorkgroups()](Web-API-GPUComputePassEncoder-dispatchWorkgroups--bf60985336.md)
  - : Dispatches a specific grid of workgroups to perform the work being done by the current [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline).
- [dispatchWorkgroupsIndirect()](Web-API-GPUComputePassEncoder-dispatchWorkgroupsIndirect--9ef38ab072.md)
  - : Dispatches a grid of workgroups, defined by the parameters of a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md), to perform the work being done by the current [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline).
- [end()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/end)
  - : Completes recording of the current compute pass command sequence.
- [insertDebugMarker()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/insertDebugMarker)
  - : Marks a specific point in a series of encoded commands with a label.
- [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/popDebugGroup)
  - : Ends a debug group, which is begun with a [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/pushDebugGroup) call.
- [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/pushDebugGroup)
  - : Begins a debug group, which is marked with a specified label, and will contain all subsequent encoded commands up until a [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/popDebugGroup) method is invoked.
- [setBindGroup()](Web-API-GPUComputePassEncoder-setBindGroup--d78b2a412c.md)
  - : Sets the [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) to use for subsequent compute commands, for a given index.
- [setPipeline()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/setPipeline)
  - : Sets the [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) to use for this compute pass.

## Examples

In our [basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/), several commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md). Most of these commands originate from the `GPUComputePassEncoder` created via [GPUCommandEncoder.beginComputePass()](Web-API-GPUCommandEncoder-beginComputePass--37b61bc65e.md).

```js
// …

// Create GPUCommandEncoder to encode commands to issue to the GPU
const commandEncoder = device.createCommandEncoder();

// Create GPUComputePassEncoder to initiate compute pass
const passEncoder = commandEncoder.beginComputePass();

// Issue commands
passEncoder.setPipeline(computePipeline);
passEncoder.setBindGroup(0, bindGroup);
passEncoder.dispatchWorkgroups(Math.ceil(BUFFER_SIZE / 64));

// End the compute pass
passEncoder.end();

// Copy output buffer to staging buffer
commandEncoder.copyBufferToBuffer(
  output,
  0, // Source offset
  stagingBuffer,
  0, // Destination offset
  BUFFER_SIZE,
);

// End frame by passing array of command buffers to command queue for execution
device.queue.submit([commandEncoder.finish()]);

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
