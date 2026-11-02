---
title: 'MDN — GPUComputePassEncoder: dispatchWorkgroupsIndirect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroupsIndirect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5c0f9a3d28667fec65168bf7111853093e01266b055f0ffb92c67515a8b363ff
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 276
---

# MDN — GPUComputePassEncoder: dispatchWorkgroupsIndirect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) · [GPUComputePassEncoder: dispatchWorkgroups() method](Web-API-GPUComputePassEncoder-dispatchWorkgroups--bf60985336.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroupsIndirect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/dispatchworkgroupsindirect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/dispatchworkgroupsindirect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUComputePassEncoder.dispatchWorkgroupsIndirect`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`dispatchWorkgroupsIndirect()`** method of the
[GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) interface dispatches a grid of workgroups, defined by the parameters of a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md), to perform the work being done by the current [GPUComputePipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePipeline) (i.e., set via [GPUComputePassEncoder.setPipeline()](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/setPipeline)).

## Syntax

```js-nolint
dispatchWorkgroupsIndirect(indirectBuffer, indirectOffset)
```

### Parameters

- `indirectBuffer`
  - : A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) containing the X, Y, and Z dimensions of the grid of workgroups to dispatch. The buffer must contain a tightly packed block of three 32-bit unsigned integer values representing the dimensions (12 bytes total), given in the same order as the arguments for [GPUComputePassEncoder.dispatchWorkgroups()](Web-API-GPUComputePassEncoder-dispatchWorkgroups--bf60985336.md). So for example:

    ```js
    const uint32 = new Uint32Array(3);
    uint32[0] = 25; // The X value
    uint32[1] = 1; // The Y value
    uint32[2] = 1; // The Z value

    // Write values into a GPUBuffer
    device.queue.writeBuffer(buffer, 0, uint32, 0, uint32.length);
    ```

- `indirectOffset`
  - : The offset, in bytes, into `indirectBuffer` where the dimension data begins.

> [!NOTE]
> The X, Y, and Z dimension values passed to [GPUComputePassEncoder.dispatchWorkgroups()](Web-API-GPUComputePassEncoder-dispatchWorkgroups--bf60985336.md) and `dispatchWorkgroupsIndirect()` are the number of workgroups to dispatch for each dimension, not the number of shader invocations to perform across each dimension. This matches the behavior of modern native GPU APIs, but differs from the behavior of OpenCL. This means that if a [GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule) defines an entry point with `@workgroup_size(4, 4)`, and work is dispatched to it with the call `dispatchWorkgroupsIndirect(indirectBuffer);` with `indirectBuffer` specifying X and Y dimensions of 8 and 8, the entry point will be invoked 1024 times total — Dispatching a 4 x 4 workgroup 8 times along both the X and Y axes. `4 * 4 * 8 * 8 = 1024`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`dispatchWorkgroupsIndirect()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) becomes invalid:

- `indirectBuffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) contains the `GPUBufferUsage.INDIRECT` flag.
- `indirectOffset` + the total size specified by the `X`, `Y`, and `Z` dimensions is less than or equal to the `indirectBuffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size).
- `indirectOffset` is a multiple of 4.

## Examples

```js
// Set global buffer size
const BUFFER_SIZE = 1000;

// Compute shader; note workgroup size of 64
const shader = `
@group(0) @binding(0)
var<storage, read_write> output: array<f32>;

@compute @workgroup_size(64)

...

`;

// …

// Create GPUCommandEncoder to encode commands to issue to the GPU
const commandEncoder = device.createCommandEncoder();

// Initiate compute pass
const passEncoder = commandEncoder.beginComputePass();

// Issue commands
passEncoder.setPipeline(computePipeline);
passEncoder.setBindGroup(0, bindGroup);

const uint32 = new Uint32Array(3);
// Note workgroupCountX is set based on the global buffer size and the shader workgroup count.
uint32[0] = Math.ceil(BUFFER_SIZE / 64);
uint32[1] = 1;
uint32[2] = 1;

const workgroupDimensions = device.createBuffer({
  size: 12,
  usage: GPUBufferUsage.COPY_DST | GPUBufferUsage.INDIRECT,
});
device.queue.writeBuffer(workgroupDimensions, 0, uint32, 0, uint32.length);

passEncoder.dispatchWorkgroupsIndirect(workgroupDimensions, 0);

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroupsIndirect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/dispatchWorkgroupsIndirect)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
