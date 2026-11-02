---
title: 'MDN — GPUComputePassEncoder: setBindGroup() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/setBindGroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: af50341a1ab92c0a386903f2dfdf107682748cc6dd42007b7cf679e02487a98b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 393
---

# MDN — GPUComputePassEncoder: setBindGroup() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroupLayout() method](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/setBindGroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/setbindgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucomputepassencoder/setbindgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUComputePassEncoder.setBindGroup`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setBindGroup()`** method of the
[GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) interface sets the [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) to use for subsequent compute commands, for a given index.

## Syntax

```js-nolint
setBindGroup(index, bindGroup)
setBindGroup(index, bindGroup, dynamicOffsets)
setBindGroup(index, bindGroup, dynamicOffsets, dynamicOffsetsStart,
             dynamicOffsetsLength)
```

### Parameters

- `index`
  - : The index to set the bind group at. This matches the `n` index value of the corresponding [`@group(n)`](https://gpuweb.github.io/gpuweb/wgsl/#attribute-group) attribute in the shader code ([GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule)) used in the related pipeline.
- `bindGroup`
  - : The [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) to use for subsequent compute commands, or `null`, in which case any previously-set bind group in the given slot is unset.
- `dynamicOffsets` *[optional]*
  - : A value specifying the offset, in bytes, for each entry in `bindGroup` with `hasDynamicOffset: true` set (i.e., in the descriptor of the [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) call that created the [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) object that the `bindGroup` is based on). This value can be:
    - An array of numbers specifying the different offsets.
    - A [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) containing numbers specifying the offsets.

If a [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) value is specified for `dynamicOffsets`, both of the following parameters are also required:

- `dynamicOffsetsStart`
  - : A number specifying the offset, in array elements, into `dynamicOffsetsData`, where the dynamic offset data begins.
- `dynamicOffsetsLength`
  - : A number specifying the number of dynamic offset values to be read from in `dynamicOffsetsData`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

For `setBindGroup()` calls that use a [Uint32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint32Array--a8f79eefe5.md) value for `dynamicOffsets`, the call will throw with a [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) if:

- `dynamicOffsetsStart` is less than 0.
- `dynamicOffsetsStart` + `dynamicOffsetsLength` is greater than `dynamicOffsets.length`.

### Validation

The following criteria must be met when calling **`dispatchWorkgroups()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) becomes invalid:

- `index` is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxBindGroups` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- `dynamicOffsets.length` is the same as the number of entries in `bindGroup` with `hasDynamicOffset: true` set.
- For `bindGroup` entries where the bound `buffer`'s `type` is `"uniform"` (see [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)), each number in `dynamicOffsets` is a multiple of the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `minUniformBufferOffsetAlignment` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- For `bindGroup` entries where the bound `buffer`'s `type` is `"storage"` or `"read-only-storage"` (see [GPUDevice.createBindGroupLayout()](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)), each number in `dynamicOffsets` is a multiple of the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `minStorageBufferOffsetAlignment` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- For each `bindGroup` entry, the bound `buffer`'s `offset`, plus the corresponding layout entry's `minBindingSize`, plus the corresponding dynamic offset specified in `dynamicOffsets`, is less than or equal to the bound `buffer`'s `size`.

## Examples

### Set bind group

In our [basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/), several commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md). Most of these commands originate from the [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) created via `beginComputePass()`. The `setBindGroup()` call used here is the simplest form, just specifying index and bind group.

```js
const BUFFER_SIZE = 1000;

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

### Unset bind group

```js
// Set bind group in slot 0
passEncoder.setBindGroup(0, bindGroup);

// Later, unset bind group in slot 0
passEncoder.setBindGroup(0, null);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/setBindGroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUComputePassEncoder/setBindGroup)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
