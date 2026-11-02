---
title: 'MDN — GPUQueue: submit() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/submit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ad28bf39cc8ccb38af8464fcd7d03feda585dec96f5d9915623b08c9a81db78
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 229
---

# MDN — GPUQueue: submit() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: mapAsync() method](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUDevice: importExternalTexture() method](Web-API-GPUDevice-importExternalTexture--577c3fa1d2.md) · [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) · [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/submit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/submit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/submit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUQueue.submit`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`submit()`** method of the
[GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) interface schedules the execution of command buffers represented by one or more [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) objects by the GPU.

## Syntax

```js-nolint
submit(commandBuffers)
```

### Parameters

- `commandBuffers`
  - : An array of [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) objects containing the commands to be enqueued for processing by the GPU. The array must not contain duplicate `GPUCommandBuffer` objects — each one can only be submitted once per `submit()` call.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`submit()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) becomes invalid:

- The array of [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) objects referenced in the `submit()` call does not contain duplicates.
- Any [GPUBuffer](Web-API-GPUBuffer--a36108a734.md), [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md), and [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) objects used in the encoded commands are available for use, i.e., not unavailable (`GPUBuffer`s are unavailable if they are currently [mapped](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md)) or destroyed (with the `destroy()` method).
- Any [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) objects used in the encoded commands are not expired (they expire automatically shortly after being imported via [importExternalTexture()](Web-API-GPUDevice-importExternalTexture--577c3fa1d2.md)).
- If a [GPUQuerySet](Web-API-GPUQuerySet--ee85e24925.md) object used in an encoded command is of type `"occlusion"` query, it is not already used, except by [GPURenderPassEncoder.beginOcclusionQuery()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderPassEncoder/beginOcclusionQuery).

## Examples

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), a number of commands are recorded via a [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md):

```js
// …

// Create GPUCommandEncoder
const commandEncoder = device.createCommandEncoder();

// Create GPURenderPassDescriptor to tell WebGPU which texture to draw into, then initiate render pass

const renderPassDescriptor = {
  colorAttachments: [
    {
      clearValue: clearColor,
      loadOp: "clear",
      storeOp: "store",
      view: context.getCurrentTexture().createView(),
    },
  ],
};

const passEncoder = commandEncoder.beginRenderPass(renderPassDescriptor);

// Draw a triangle

passEncoder.setPipeline(renderPipeline);
passEncoder.setVertexBuffer(0, vertexBuffer);
passEncoder.draw(3);

// End the render pass

passEncoder.end();

// …
```

The commands encoded by the [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) are recoded into a [GPUCommandBuffer](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandBuffer) using the [GPUCommandEncoder.finish()](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/finish) method. The command buffer is then passed into the queue via a `submit()` call, ready to be processed by the GPU.

```js
device.queue.submit([commandEncoder.finish()]);
```

> [!NOTE]
> Study the [WebGPU samples](https://webgpu.github.io/webgpu-samples/) to find more queue examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/submit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/submit)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
