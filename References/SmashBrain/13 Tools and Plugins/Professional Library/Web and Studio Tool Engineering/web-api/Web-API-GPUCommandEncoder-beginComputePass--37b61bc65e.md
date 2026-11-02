---
title: 'MDN — GPUCommandEncoder: beginComputePass() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginComputePass
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1a815f1bf0d8544d9eb9808889cb97674b205f7fe142041745c1a534dd87e943
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 268
---

# MDN — GPUCommandEncoder: beginComputePass() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginComputePass) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/begincomputepass/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/begincomputepass/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUCommandEncoder.beginComputePass`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`beginComputePass()`** method of the
[GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) interface starts encoding a compute pass, returning a [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) that can be used to control computation.

## Syntax

```js-nolint
beginComputePass()
beginComputePass(descriptor)
```

### Parameters

- `descriptor` *[optional]*
  - : An object containing the following properties:
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `timestampWrites` *[optional]*
      - : An array of objects defining where and when timestamp query values will be written for this pass. These objects have the following properties:
        - `querySet`
          - : A [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) of type `"timestamp"` that the timestamp query results will be written to.
        - `beginningOfPassWriteIndex`
          - : A number specifying the query index in `querySet` where the timestamp at the beginning of the render pass will be written. This is optional - if not defined, no timestamp will be written for the beginning of the pass.
        - `endOfPassWriteIndex`
          - : A number specifying the query index in `querySet` where the timestamp at the end of the render pass will be written. This is optional - if not defined, no timestamp will be written for the end of the pass.

        > [!NOTE]
        > The `timestamp-query` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled to use timestamp queries. Timestamp query values are written in nanoseconds, but how the value is determined is implementation-defined.

### Return value

A [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) object instance.

### Validation

The following criteria must be met when calling **`beginComputePass()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) is returned:

- The `timestamp-query` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) is enabled in the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md).

## Examples

In our [basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/), several commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md). Most of these commands originate from the [GPUComputePassEncoder](Web-API-GPUComputePassEncoder--571efae1f1.md) created via `beginComputePass()`.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginComputePass)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/beginComputePass)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
