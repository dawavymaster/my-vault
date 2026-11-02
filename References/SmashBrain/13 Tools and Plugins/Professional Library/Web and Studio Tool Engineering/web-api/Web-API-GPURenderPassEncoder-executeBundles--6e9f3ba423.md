---
title: 'MDN — GPURenderPassEncoder: executeBundles() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/executeBundles
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e33ec14a6eaad1a9a686336326a2b1f07140256dcf614b8c02cf9bf3fd649ee5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — GPURenderPassEncoder: executeBundles() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUDevice: createRenderBundleEncoder() method](Web-API-GPUDevice-createRenderBundleEncoder--0ece1c94a0.md) · [GPUDevice: createRenderPipeline() method](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) · [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) · [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/executeBundles) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/executebundles/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderpassencoder/executebundles/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPURenderPassEncoder.executeBundles`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`executeBundles()`** method of the
[GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) interface executes commands previously recorded into the referenced [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md)s, as part of this render pass.

> [!NOTE]
> After calling `executeBundles()` the currently set vertex buffers, index buffers, bind groups, and pipeline are all cleared, even if no bundles are actually executed.

## Syntax

```js-nolint
executeBundles(bundles)
```

### Parameters

- `bundles`
  - : An array of [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) objects, containing the pre-recorded commands to execute.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`executeBundles()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) becomes invalid.

For each [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md):

- If the render pass's `depthReadOnly` property (as specified in the descriptor of the originating [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) call) is `true`, then the bundle's `depthReadOnly` property (as specified in the descriptor of the [GPUDevice.createRenderBundleEncoder()](Web-API-GPUDevice-createRenderBundleEncoder--0ece1c94a0.md) call that created the originating [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md)) is also `true`.
- If the render pass's `stencilReadOnly` property (as specified in the descriptor of the originating [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) call) is `true`, then the bundle's `stencilReadOnly` property (as specified in the descriptor of the [GPUDevice.createRenderBundleEncoder()](Web-API-GPUDevice-createRenderBundleEncoder--0ece1c94a0.md) call that created the originating [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md)) is also `true`.
- The layout of the render pipeline specified in [GPURenderPassEncoder.setPipeline()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/setPipeline) (as defined in the descriptor of the originating [GPUDevice.createRenderPipeline()](Web-API-GPUDevice-createRenderPipeline--71078d7b6f.md) call) equals the layout of the render bundle pipeline specified in [GPURenderBundleEncoder.setPipeline()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setPipeline).

## Examples

In the WebGPU Samples [Animometer example](https://webgpu.github.io/webgpu-samples/samples/animometer/), a lot of like operations are done on many different objects simultaneously. `executeBundles()` is used to reuse the work on multiple render passes to improve performance. Study the example code listing for the full context.

```js
// …

return function doDraw(timestamp) {
  if (startTime === undefined) {
    startTime = timestamp;
  }
  uniformTime[0] = (timestamp - startTime) / 1000;
  device.queue.writeBuffer(uniformBuffer, timeOffset, uniformTime.buffer);

  renderPassDescriptor.colorAttachments[0].view = context
    .getCurrentTexture()
    .createView();

  const commandEncoder = device.createCommandEncoder();
  const passEncoder = commandEncoder.beginRenderPass(renderPassDescriptor);

  if (settings.renderBundles) {
    passEncoder.executeBundles([renderBundle]);
  } else {
    recordRenderPass(passEncoder);
  }

  passEncoder.end();
  device.queue.submit([commandEncoder.finish()]);
};

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/executeBundles)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/executeBundles)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
