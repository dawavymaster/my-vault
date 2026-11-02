---
title: MDN — GPURenderBundleEncoder
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2141cb4327fd604ad2a9ac7204d1c8d55948aaea4cf0799da6943cfd6bf3edc3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 517
---

# MDN — GPURenderBundleEncoder

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUDevice: createRenderBundleEncoder() method](Web-API-GPUDevice-createRenderBundleEncoder--0ece1c94a0.md) · [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) · [GPURenderBundleEncoder: drawIndexedIndirect() method](Web-API-GPURenderBundleEncoder-drawIndexedIndirect--d3a6dda59e.md) · [GPURenderBundleEncoder: drawIndirect() method](Web-API-GPURenderBundleEncoder-drawIndirect--d39c432908.md) · [GPURenderBundleEncoder: setBindGroup() method](Web-API-GPURenderBundleEncoder-setBindGroup--3e548d498c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPURenderBundleEncoder`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPURenderBundleEncoder`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) is used to pre-record bundles of commands.

The command bundles are encoded by calling the methods of `GPURenderBundleEncoder`; once the desired commands have been encoded, they are recorded into a [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) object instance using the [GPURenderBundleEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/finish) method. These render bundles can then be reused across multiple render passes by passing the `GPURenderBundle` objects into [GPURenderPassEncoder.executeBundles()](Web-API-GPURenderPassEncoder-executeBundles--6e9f3ba423.md) calls.

In effect, this is like a partial render pass — `GPURenderBundleEncoder`s have all the same functionality available as [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md)s, except that they can't begin and end occlusion queries, and can't set the scissor rect, viewport, blend constant, and stencil reference. The `GPURenderBundle` will inherit all these values from the [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) that executes it.

> [!NOTE]
> Currently set vertex buffers, index buffers, bind groups, and pipeline are all cleared prior to executing a render bundle, and once the render bundle has finished executing.

Reusing pre-recoded commands can significantly improve app performance in situations where JavaScript draw call overhead is a bottleneck. Render bundles are most effective in situations where a batch of objects will be drawn the same way across multiple views or frames, with the only differences being the buffer content being used (such as updated matrix uniforms). A good example is VR rendering. Recording the rendering as a render bundle and then tweaking the view matrix and replaying it for each eye is a more efficient way to issue draw calls for both renderings of the scene.

A `GPURenderBundleEncoder` object instance is created via the [GPUDevice.createRenderBundleEncoder()](Web-API-GPUDevice-createRenderBundleEncoder--0ece1c94a0.md) property.

> [!NOTE]
> The methods of `GPURenderBundleEncoder` are functionally identical to their equivalents available on [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md), except for [GPURenderBundleEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/finish), which is similar in purpose to [GPUCommandEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/finish).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder)

## Instance properties

- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/label)
  - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

## Instance methods

- [draw()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/draw)
  - : Draw primitives based on the vertex buffers provided by [setVertexBuffer()](Web-API-GPURenderBundleEncoder-setVertexBuffer--bef70c4677.md).
- [drawIndexed()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/drawIndexed)
  - : Draw indexed primitives based on the vertex and index buffers provided by [setVertexBuffer()](Web-API-GPURenderBundleEncoder-setVertexBuffer--bef70c4677.md) and [setIndexBuffer()](Web-API-GPURenderBundleEncoder-setIndexBuffer--859569deaa.md)
- [drawIndirect()](Web-API-GPURenderBundleEncoder-drawIndirect--d39c432908.md)
  - : Draw primitives using parameters read from a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).
- [drawIndexedIndirect()](Web-API-GPURenderBundleEncoder-drawIndexedIndirect--d3a6dda59e.md)
  - : Draw indexed primitives using parameters read from a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).

- [finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/finish)
  - : Completes recording of the current render pass command sequence.

- [insertDebugMarker()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/insertDebugMarker)
  - : Marks a specific point in a series of encoded commands with a label.
- [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/popDebugGroup)
  - : Ends a debug group, which is begun with a [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/pushDebugGroup) call.
- [pushDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/pushDebugGroup)
  - : Begins a debug group, which is marked with a specified label, and will contain all subsequent encoded commands up until a [popDebugGroup()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/popDebugGroup) method is invoked.
- [setBindGroup()](Web-API-GPURenderBundleEncoder-setBindGroup--3e548d498c.md)
  - : Sets the [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) to use for subsequent render bundle commands, for a given index.

- [setIndexBuffer()](Web-API-GPURenderBundleEncoder-setIndexBuffer--859569deaa.md)
  - : Sets the current [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) that will provide index data for subsequent drawing commands.

- [setPipeline()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setPipeline)
  - : Sets the [GPURenderPipeline](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPipeline) to use for this render bundle.

- [setVertexBuffer()](Web-API-GPURenderBundleEncoder-setVertexBuffer--bef70c4677.md)
  - : Sets or unsets the current [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) that will provide vertex data for subsequent drawing commands.

## Examples

In the WebGPU Samples [Animometer example](https://webgpu.github.io/webgpu-samples/samples/animometer/), a lot of like operations are done on many different objects simultaneously. A bundle of commands is encoded using the following function:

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

Later on, a `GPURenderBundleEncoder` is created, the function is invoked, and the command bundle is recorded into a [GPURenderBundle](Web-API-GPURenderBundle--74847ebd92.md) using [GPURenderBundleEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/finish):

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
