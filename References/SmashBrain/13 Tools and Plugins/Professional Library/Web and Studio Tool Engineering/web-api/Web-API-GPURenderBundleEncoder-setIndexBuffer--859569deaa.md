---
title: 'MDN — GPURenderBundleEncoder: setIndexBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setIndexBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24908de1bf85c39216888da3b4a529271fb9fe910512213ab4b76a2d526aad7d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 255
---

# MDN — GPURenderBundleEncoder: setIndexBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPURenderPassEncoder: setIndexBuffer() method](Web-API-GPURenderPassEncoder-setIndexBuffer--cb9637d1dd.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setIndexBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/setindexbuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/setindexbuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPURenderBundleEncoder.setIndexBuffer`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`setIndexBuffer()`** method of the
[GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) interface sets the current [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) that will provide index data for subsequent drawing commands.

> [!NOTE]
> This method is functionally identical to its equivalent on [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) — [setIndexBuffer()](Web-API-GPURenderPassEncoder-setIndexBuffer--cb9637d1dd.md).

## Syntax

```js-nolint
setIndexBuffer(buffer, indexFormat, offset, size)
```

### Parameters

- `buffer`
  - : A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) representing the buffer containing the index data to use for subsequent drawing commands.
- `indexFormat`
  - : An enumerated value that defines the format of the index data contained in `buffer`. Possible values are:
    - `"uint16"`
    - `"uint32"`
- `offset` *[optional]*
  - : A number representing the offset, in bytes, into `buffer` where the index data begins. If omitted, `offset` defaults to 0.
- `size` *[optional]*
  - : A number representing the size, in bytes, of the index data contained in `buffer`. If omitted, `size` defaults to the `buffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size) - `offset`.

#### Note on indexFormat

`indexFormat` determines both the data type of index values in a buffer and, when used with a pipeline that specifies a strip primitive topology (`"line-strip"` or `"triangle-strip"`), also determines the primitive restart value. The primitive restart value is an index value indicating that a new primitive should be started rather than continuing to construct the strip with the prior indexed vertices. The value is `0xFFFF` for `"uint16"`, or `0xFFFFFFFF` for `"uint32"`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`setIndexBuffer()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) becomes invalid:

- `buffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) contains the `GPUBufferUsage.INDEX` flag.
- `offset` + `size` is less than or equal to the `buffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size).
- `offset` is a multiple of `indexFormat`'s byte size (2 for `"uint16"`, 4 for `"uint32"`).

## Examples

```js
// …

const bundleEncoder = device.createRenderBundleEncoder(descriptor);

bundleEncoder.setPipeline(pipeline);
bundleEncoder.setBindGroup(0, sceneBindGroupForRender);
bundleEncoder.setBindGroup(1, modelBindGroup);
bundleEncoder.setVertexBuffer(0, vertexBuffer);
bundleEncoder.setIndexBuffer(indexBuffer, "uint16");
bundleEncoder.drawIndexed(indexCount);

const renderBundle = bundleEncoder.finish();

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setIndexBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/setIndexBuffer)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
