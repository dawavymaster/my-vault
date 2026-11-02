---
title: 'MDN — GPURenderBundleEncoder: drawIndexedIndirect() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/drawIndexedIndirect
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e39552410f91ad8dccfe2c55ec6491dc44a054b49f450d2d2be04502416bdae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — GPURenderBundleEncoder: drawIndexedIndirect() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) · [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) · [GPURenderPassEncoder: drawIndexedIndirect() method](Web-API-GPURenderPassEncoder-drawIndexedIndirect--1edfb53d5e.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/drawIndexedIndirect) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/drawindexedindirect/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpurenderbundleencoder/drawindexedindirect/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPURenderBundleEncoder.drawIndexedIndirect`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`drawIndexedIndirect()`** method of the
[GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) interface draws indexed primitives using parameters read from a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).

> [!NOTE]
> This method is functionally identical to its equivalent on [GPURenderPassEncoder](Web-API-GPURenderPassEncoder--0deb64b524.md) — [drawIndexedIndirect()](Web-API-GPURenderPassEncoder-drawIndexedIndirect--1edfb53d5e.md).

## Syntax

```js-nolint
drawIndexedIndirect(indirectBuffer, indirectOffset)
```

### Parameters

- `indirectBuffer`
  - : A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) containing the `indexCount`, `instanceCount`, `firstIndex`, `baseVertex`, and `firstInstance` values needed to carry out the drawing operation. The buffer must contain a tightly packed block of five 32-bit unsigned integer values representing the values (20 bytes total), given in the same order as the arguments for [GPURenderBundleEncoder.drawIndexed()](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/drawIndexed). So for example:

    ```js
    const uint32 = new Uint32Array(5);
    uint32[0] = 3; // The indexCount value
    uint32[1] = 1; // The instanceCount value
    uint32[2] = 0; // The firstIndex value
    uint32[3] = 0; // The baseVertex value
    uint32[4] = 0; // The firstInstance value

    // Write values into a GPUBuffer
    device.queue.writeBuffer(buffer, 0, uint32, 0, uint32.length);
    ```

    > [!NOTE]
    > The `indirect-first-instance` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled for non-zero `firstInstance` values to be used. If the `indirect-first-instance` feature is not enabled and `firstInstance` is not zero, the `drawIndexedIndirect()` call will be treated as a no-op.

- `indirectOffset`
  - : The offset, in bytes, into `indirectBuffer` where the value data begins.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`drawIndirect()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPURenderBundleEncoder](Web-API-GPURenderBundleEncoder--d5bfdb02ad.md) becomes invalid:

- `indirectBuffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) contains the `GPUBufferUsage.INDIRECT` flag.
- `indirectOffset` + the total size specified by the value parameters in the `indirectBuffer` is less than or equal to the `indirectBuffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size).
- `indirectOffset` is a multiple of 4.

## Examples

```js
// …

// Create GPURenderBundleEncoder
const bundleEncoder = device.createRenderBundleEncoder(descriptor);

// Set pipeline and vertex buffer
bundleEncoder.setPipeline(renderPipeline);
bundleEncoder.setVertexBuffer(0, vertexBuffer);
bundleEncoder.setIndexBuffer(indexBuffer, "uint16");

// Create drawIndexedIndirect values
const uint32 = new Uint32Array(5);
uint32[0] = 3;
uint32[1] = 1;
uint32[2] = 0;
uint32[3] = 0;
uint32[4] = 0;

// Create a GPUBuffer and write the draw values into it
const drawValues = device.createBuffer({
  size: 20,
  usage: GPUBufferUsage.COPY_DST | GPUBufferUsage.INDIRECT,
});
device.queue.writeBuffer(drawValues, 0, uint32, 0, uint32.length);

// Draw the vertices
bundleEncoder.drawIndexedIndirect(drawValues, 0);

// End the bundle recording
const renderBundle = bundleEncoder.finish();

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/drawIndexedIndirect)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPURenderBundleEncoder/drawIndexedIndirect)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
