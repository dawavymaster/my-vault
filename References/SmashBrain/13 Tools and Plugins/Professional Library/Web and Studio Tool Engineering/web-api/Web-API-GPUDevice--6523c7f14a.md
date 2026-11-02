---
title: MDN — GPUDevice
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2724882b70ef4a3b6828b502ad386ab357af00eb6d83bd55d101e3262079ecc7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 565
---

# MDN — GPUDevice

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [GPUAdapter: requestDevice() method](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) · [GPUAdapterInfo](Web-API-GPUAdapterInfo--3d87718c7b.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUDevice`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUDevice`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) represents a logical GPU device. This is the main interface through which the majority of WebGPU functionality is accessed.

A `GPUDevice` object is requested using the [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice)

## Instance properties

_Inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [adapterInfo](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/adapterInfo) *[read-only]*
  - : A [GPUAdapterInfo](Web-API-GPUAdapterInfo--3d87718c7b.md) object containing identifying information about the device's originating adapter.

- [features](Web-API-GPUDevice-features--81248c7ff5.md) *[read-only]*
  - : A [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) object that describes additional functionality supported by the device.

- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

- [limits](Web-API-GPUDevice-limits--1261a774a2.md) *[read-only]*
  - : A [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) object that describes the limits supported by the device.

- [lost](Web-API-GPUDevice-lost--17fa83ad2a.md) *[read-only]*
  - : Contains a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that remains pending throughout the device's lifetime and resolves with a [GPUDeviceLostInfo](https://developer.mozilla.org/en-US/docs/Web/API/GPUDeviceLostInfo) object when the device is lost.

- [queue](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/queue) *[read-only]*
  - : Returns the primary [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) for the device.

## Instance methods

_Inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md)
  - : Creates a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) based on a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) that defines a set of resources to be bound together in a group and how those resources are used in shader stages.

- [createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)
  - : Creates a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) that defines the structure and purpose of related GPU resources such as buffers that will be used in a pipeline, and is used as a template when creating [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup)s.

- [createBuffer()](Web-API-GPUDevice-createBuffer--014d069a8f.md)
  - : Creates a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) in which to store raw data to use in GPU operations.

- [createCommandEncoder()](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createCommandEncoder)
  - : Creates a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md), which is used to encode commands to be issued to the GPU.

- [createComputePipeline()](Web-API-GPUDevice-createComputePipeline--717c9a8efd.md)
  - : Creates a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) that can control the compute shader stage and be used in a [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md).

- [createComputePipelineAsync()](Web-API-GPUDevice-createComputePipelineAsync--c542666749.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline), which can control the compute shader stage and be used in a [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md), once the pipeline can be used without any stalling.

- [createPipelineLayout()](Web-API-GPUDevice-createPipelineLayout--32d0147181.md)
  - : Creates a [GPUPipelineLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUPipelineLayout) that defines the [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout)s used by a pipeline. [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup)s used with the pipeline during command encoding must have compatible [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout)s.

- [createQuerySet()](Web-API-GPUDevice-createQuerySet--50b3a8db11.md)
  - : Creates a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) that can be used to record the results of queries on passes, such as occlusion or timestamp queries.

- [createRenderBundleEncoder()](Web-API-GPUDevice-createRenderBundleEncoder--0ece1c94a0.md)
  - : Creates a [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) that can be used to pre-record bundles of commands. These can be reused in [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md)s via the [executeBundles()](Web-API-GPURenderPassEncoder-executeBundles--6e9f3ba423.md) method, as many times as required.

- [createRenderPipeline()](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md)
  - : Creates a [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline) that can control the vertex and fragment shader stages and be used in a [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) or [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md).

- [createRenderPipelineAsync()](Web-API-GPUDevice-createRenderPipelineAsync--07db2991cf.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline), which can control the vertex and fragment shader stages and be used in a [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) or [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md), once the pipeline can be used without any stalling.

- [createSampler()](Web-API-GPUDevice-createSampler--9f7667dced.md)
  - : Creates a [GPUSampler](https://developer.mozilla.org/en-US/docs/Web/API/GPUSampler), which controls how shaders transform and filter texture resource data.

- [createShaderModule()](Web-API-GPUDevice-createShaderModule--6c8fe74afa.md)
  - : Creates a [GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule) from a string of WGSL source code.

- [createTexture()](Web-API-GPUDevice-createTexture--3b462893a9.md)
  - : Creates a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) in which to store texture data to use in GPU rendering operations.

- [destroy()](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/destroy)
  - : Destroys the device, preventing further operations on it.

- [importExternalTexture()](Web-API-GPUDevice-importExternalTexture--577c3fa1d2.md)
  - : Takes an [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) as an input and returns a [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) wrapper object containing a snapshot of the video that can be used in GPU rendering operations.

- [popErrorScope()](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/popErrorScope)
  - : Pops an existing GPU error scope from the error scope stack and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to an object ([GPUInternalError](Web-API-GPUInternalError--04e7851e99.md), [GPUOutOfMemoryError](Web-API-GPUOutOfMemoryError--b6abbf3c81.md), or [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)) describing the first error captured in the scope, or `null` if no error occurred.

- [pushErrorScope()](Web-API-GPUDevice-pushErrorScope--f5c69925d6.md)
  - : Pushes a new GPU error scope onto the device's error scope stack, allowing you to capture errors of a particular type.

## Events

- [uncapturederror](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/uncapturederror_event)
  - : Fired when an error is thrown that has not been observed by a GPU error scope, to provide a way to report unexpected errors. Known error cases should be handled using [pushErrorScope()](Web-API-GPUDevice-pushErrorScope--f5c69925d6.md) and [popErrorScope()](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/popErrorScope).

## Examples

```js
async function init() {
  if (!navigator.gpu) {
    throw Error("WebGPU not supported.");
  }

  const adapter = await navigator.gpu.requestAdapter();
  if (!adapter) {
    throw Error("Couldn't request WebGPU adapter.");
  }

  const device = await adapter.requestDevice();

  const shaderModule = device.createShaderModule({
    code: shaders,
  });

  // …
}
```

See the individual member pages listed above and the following demo sites for a lot more examples of `GPUDevice` usage:

- [Basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/)
- [Basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/)
- [WebGPU samples](https://webgpu.github.io/webgpu-samples/)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
