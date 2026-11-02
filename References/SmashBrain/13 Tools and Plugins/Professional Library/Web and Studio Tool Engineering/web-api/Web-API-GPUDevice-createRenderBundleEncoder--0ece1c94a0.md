---
title: 'MDN — GPUDevice: createRenderBundleEncoder() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderBundleEncoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 583ec4056e9d933973d172c47d30670db588d3b847b9892f44497392053b3d96
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 273
---

# MDN — GPUDevice: createRenderBundleEncoder() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) · [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPURenderPassEncoder: executeBundles() method](Web-API-GPURenderPassEncoder-executeBundles--6e9f3ba423.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderBundleEncoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createrenderbundleencoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createrenderbundleencoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createRenderBundleEncoder`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createRenderBundleEncoder()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) that can be used to pre-record bundles of commands. These can be reused in [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md)s via the [executeBundles()](Web-API-GPURenderPassEncoder-executeBundles--6e9f3ba423.md) method, as many times as required.

## Syntax

```js-nolint
createRenderBundleEncoder(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `colorFormats`
      - : An array of enumerated values specifying the expected color formats for render targets. For possible values, see the [`GPUTextureFormat` definition](https://gpuweb.github.io/gpuweb/#depth-or-stencil-format) in the spec.
    - `depthReadOnly` *[optional]*
      - : A boolean. If `true`, specifies that executing any [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) created by the [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) will not modify the depth component of the `depthStencilFormat` when executed. If omitted, `depthReadOnly` will default to `false`.
    - `depthStencilFormat` *[optional]*
      - : An enumerated value that specifies the expected depth-or-stencil format for render targets. For possible values, see the [Depth-stencil formats](https://gpuweb.github.io/gpuweb/#depth-or-stencil-format) section of the spec.
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `sampleCount` *[optional]*
      - : A number representing the expected sample count for render targets.
    - `stencilReadOnly` *[optional]*
      - : A boolean. If `true`, specifies that executing any [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) created by the [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) will not modify the stencil component of the `depthStencilFormat` when executed. If omitted, `stencilReadOnly` will default to `false`.

### Return value

A [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) object instance.

## Examples

In the WebGPU Samples [Animometer example](https://webgpu.github.io/webgpu-samples/samples/animometer/), numerous similar operations are done on many different objects simultaneously. A bundle of commands is encoded using the following function:

```js
function recordRenderPass(
  passEncoder: GPURenderBundleEncoder | GPURenderPassEncoder
) {
  if (settings.dynamicOffsets) {
    passEncoder.setPipeline(dynamicPipeline);
  } else {
    passEncoder.setPipeline(pipeline);
  }
  passEncoder.setVertexBuffer(0, vertexBuffer);
  passEncoder.setBindGroup(0, timeBindGroup);
  const dynamicOffsets = [0];
  for (let i = 0; i < numTriangles; ++i) {
    if (settings.dynamicOffsets) {
      dynamicOffsets[0] = i * alignedUniformBytes;
      passEncoder.setBindGroup(1, dynamicBindGroup, dynamicOffsets);
    } else {
      passEncoder.setBindGroup(1, bindGroups[i]);
    }
    passEncoder.draw(3, 1, 0, 0);
  }
}
```

Later on, a [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) is created using `createRenderBundleEncoder()`, the function is invoked, and the command bundle is recorded into a [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) using [GPURenderBundleEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/finish):

```js
const renderBundleEncoder = device.createRenderBundleEncoder({
  colorFormats: [presentationFormat],
});
recordRenderPass(renderBundleEncoder);
const renderBundle = renderBundleEncoder.finish();
```

[GPURenderPassEncoder.executeBundles()](Web-API-GPURenderPassEncoder-executeBundles--6e9f3ba423.md) is then used to reuse the work across multiple render passes to improve performance. Study the example code listing for the full context.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderBundleEncoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createRenderBundleEncoder)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
