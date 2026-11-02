---
title: 'MDN — GPUComputePassEncoder: dispatchWorkgroups() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroups
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6aa9494bac2695749fb2deb19ea8040da41998d41c24ac5d2dcf09142d7d5b66
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 295
---

# MDN — GPUComputePassEncoder: dispatchWorkgroups() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) · [GPUComputePassEncoder: dispatchWorkgroupsIndirect() method](Web-API-GPUComputePassEncoder-dispatchWorkgroupsIndirect--9ef38ab072.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroups) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/dispatchworkgroups/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/dispatchworkgroups/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUComputePassEncoder.dispatchWorkgroups`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`dispatchWorkgroups()`** method of the
[GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) interface dispatches a specific grid of workgroups to perform the work being done by the current [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) (i.e., set via [GPUComputePassEncoder.setPipeline()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/setPipeline)).

## Syntax

```js-nolint
dispatchWorkgroups(workgroupCountX)
dispatchWorkgroups(workgroupCountX, workgroupCountY)
dispatchWorkgroups(workgroupCountX, workgroupCountY, workgroupCountZ)
```

### Parameters

- `workgroupCountX`
  - : The X dimension of the grid of workgroups to dispatch.
- `workgroupCountY` *[optional]*
  - : The Y dimension of the grid of workgroups to dispatch. If omitted, `workgroupCountY` defaults to 1.
- `workgroupCountZ` *[optional]*
  - : The Z dimension of the grid of workgroups to dispatch. If omitted, `workgroupCountZ` defaults to 1.

> [!NOTE]
> The X, Y, and Z dimension values passed to `dispatchWorkgroups()` and [GPUComputePassEncoder.dispatchWorkgroupsIndirect()](Web-API-GPUComputePassEncoder-dispatchWorkgroupsIndirect--9ef38ab072.md) are the number of workgroups to dispatch for each dimension, not the number of shader invocations to perform across each dimension. This matches the behavior of modern native GPU APIs, but differs from the behavior of OpenCL. This means that if a [GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule) defines an entry point with `@workgroup_size(4, 4)`, and work is dispatched to it with the call `passEncoder.dispatchWorkgroups(8, 8);`, the entry point will be invoked 1024 times total — Dispatching a 4 x 4 workgroup 8 times along both the X and Y axes. `4 * 4 * 8 * 8 = 1024`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`dispatchWorkgroups()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) becomes invalid:

- `workgroupCountX`, `workgroupCountY`, and `workgroupCountZ` are all less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxComputeWorkgroupsPerDimension` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).

## Examples

In our [basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/), several commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md). Most of these commands originate from the [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) created via `beginComputePass()`.

At the start of the code, we set a global buffer size of 1000. Also, note that the workgroup size in the shader is set to 64.

```js
const BUFFER_SIZE = 1000;

// Compute shader
const shader = `
@group(0) @binding(0)
var<storage, read_write> output: array<f32>;

@compute @workgroup_size(64)

...

`;
```

Later in the code, the `dispatchWorkgroups()` `workgroupCountX` parameter is set based on the global buffer size and the shader workgroup count.

```js
// …

// Create GPUCommandEncoder to encode commands to issue to the GPU
const commandEncoder = device.createCommandEncoder();

// Initiate compute pass
const passEncoder = commandEncoder.beginComputePass();

// Issue commands
passEncoder.setPipeline(computePipeline);
passEncoder.setBindGroup(0, bindGroup);
passEncoder.dispatchWorkgroups(Math.ceil(BUFFER_SIZE / 64));

// End the render pass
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroups)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroups)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
