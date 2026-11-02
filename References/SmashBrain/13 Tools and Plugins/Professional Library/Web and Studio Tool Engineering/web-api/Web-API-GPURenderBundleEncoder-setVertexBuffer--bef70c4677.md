---
title: 'MDN — GPURenderBundleEncoder: setVertexBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setVertexBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b99e52e2b5ed67b8ca1ba0f3ca15675069f92c8fc7d8b69f7184d8fad6e7143b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — GPURenderBundleEncoder: setVertexBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPURenderPassEncoder: setVertexBuffer() method](Web-API-GPURenderPassEncoder-setVertexBuffer--ae80d69dfe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setVertexBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/setvertexbuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/setvertexbuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPURenderBundleEncoder.setVertexBuffer`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setVertexBuffer()`** method of the
[GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) interface sets or unsets the current [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) for the given slot that will provide vertex data for subsequent drawing commands.

> [!NOTE]
> This method is functionally identical to its equivalent on [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) — [setVertexBuffer()](Web-API-GPURenderPassEncoder-setVertexBuffer--ae80d69dfe.md).

## Syntax

```js-nolint
setVertexBuffer(slot, buffer, offset, size)
```

### Parameters

- `slot`
  - : A number referencing the vertex buffer slot to set the vertex buffer for.
- `buffer`
  - : A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) representing the buffer containing the vertex data to use for subsequent drawing commands, or `null`, in which case any previously-set buffer in the given slot is unset.
- `offset` *[optional]*
  - : A number representing the offset, in bytes, into `buffer` where the vertex data begins. If omitted, `offset` defaults to 0.
- `size` *[optional]*
  - : A number representing the size, in bytes, of the vertex data contained in `buffer`. If omitted, `size` defaults to the `buffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size) - `offset`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`setVertexBuffer()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) becomes invalid:

- `buffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) contains the `GPUBufferUsage.VERTEX` flag.
- `slot` is less than the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxVertexBuffers` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- `offset` + `size` is less than or equal to the `buffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size).
- `offset` is a multiple of 4.

## Examples

### Set vertex buffer

```js
function recordRenderPass(passEncoder) {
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

The above snippet is taken from the WebGPU Samples [Animometer example](https://webgpu.github.io/webgpu-samples/samples/animometer/).

### Unset vertex buffer

```js
// Set vertex buffer in slot 0
passEncoder.setVertexBuffer(0, vertexBuffer);

// Later, unset vertex buffer in slot 0
passEncoder.setVertexBuffer(0, null);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setVertexBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setVertexBuffer)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
