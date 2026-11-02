---
title: 'MDN — GPUBuffer: usage property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/usage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26eb926904ecd9233d68e888c78f1d52465382e5436d48b24b2a21ed5bdb11f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 371
---

# MDN — GPUBuffer: usage property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: mapAsync() method](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) · [GPUCommandEncoder: copyBufferToBuffer() method](Web-API-GPUCommandEncoder-copyBufferToBuffer--00a50ae22e.md) · [GPUCommandEncoder: copyTextureToBuffer() method](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md) · [GPUCommandEncoder: resolveQuerySet() method](Web-API-GPUCommandEncoder-resolveQuerySet--7652c1c729.md) · [GPUComputePassEncoder: dispatchWorkgroupsIndirect() method](Web-API-GPUComputePassEncoder-dispatchWorkgroupsIndirect--9ef38ab072.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/usage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/usage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/usage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GPUBuffer.usage`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`usage`** read-only property of the
[GPUBuffer](Web-API-GPUBuffer--a36108a734.md) interface contains the [bitwise flags](https://developer.mozilla.org/en-US/docs/Glossary/bitwise%20flags) representing the allowed usages of the `GPUBuffer`.

`usage` is set via the `usage` property in the descriptor object passed into the originating [GPUDevice.createBuffer()](Web-API-GPUDevice-createBuffer--014d069a8f.md) call.

## Value

The bitwise flags representing the original usages set when the `GPUBuffer` was first created. The returned number is the sum of decimal values representing the different flags, as seen in the table below.

| Bitwise flag                   | Usage description                                                                                                                                                                                                                                                                                                                                    | Hex equiv. | Decimal equiv. |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | -------------- |
| `GPUBufferUsage.COPY_SRC`      | The buffer can be used as the source of a copy operation, for example the source argument of a [copyBufferToBuffer()](Web-API-GPUCommandEncoder-copyBufferToBuffer--00a50ae22e.md) call.                                                                                                                                                                      | 0x0004     | 4              |
| `GPUBufferUsage.COPY_DST`      | The buffer can be used as the destination of a copy/write operation, for example the destination argument of a [copyTextureToBuffer()](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md) call.                                                                                                                                                   | 0x0008     | 8              |
| `GPUBufferUsage.INDEX`         | The buffer can be used as an index buffer, for example as the `buffer` argument passed to [setIndexBuffer()](Web-API-GPURenderPassEncoder-setIndexBuffer--cb9637d1dd.md).                                                                                                                                                                                    | 0x0010     | 16             |
| `GPUBufferUsage.INDIRECT`      | The buffer can be used to store indirect command arguments, for example as the `indirectBuffer` argument of a [drawIndirect()](Web-API-GPURenderPassEncoder-drawIndirect--176c4363ec.md) or [dispatchWorkgroupsIndirect()](Web-API-GPUComputePassEncoder-dispatchWorkgroupsIndirect--9ef38ab072.md) call.                                                            | 0x0100     | 256            |
| `GPUBufferUsage.MAP_READ`      | The buffer can be mapped for reading, for example when calling [mapAsync()](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) with a `mode` of `GPUMapMode.READ`. This flag may only be combined with `GPUBufferUsage.COPY_DST`.                                                                                                                                    | 0x0001     | 1              |
| `GPUBufferUsage.MAP_WRITE`     | The buffer can be mapped for writing, for example when calling [mapAsync()](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) with a `mode` of `GPUMapMode.WRITE`. This flag may only be combined with `GPUBufferUsage.COPY_SRC`.                                                                                                                                   | 0x0002     | 2              |
| `GPUBufferUsage.QUERY_RESOLVE` | The buffer can be used to capture query results, for example as the destination argument of a [resolveQuerySet()](Web-API-GPUCommandEncoder-resolveQuerySet--7652c1c729.md) call.                                                                                                                                                                            | 0x0200     | 512            |
| `GPUBufferUsage.STORAGE`       | The buffer can be used as a storage buffer, for example as a resource in a bind group entry when creating a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) (via [createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md)), which adheres to a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) entry with a buffer binding layout `type` of `"storage"` or `"read-only-storage"`. | 0x0080     | 128            |
| `GPUBufferUsage.UNIFORM`       | The buffer can be used as a uniform buffer, for example as a resource in a bind group entry when creating a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) (via [createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md)), which adheres to a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) entry with a buffer binding layout `type` of `"uniform"`.                          | 0x0040     | 64             |
| `GPUBufferUsage.VERTEX`        | The buffer can be used as a vertex buffer, for example as the `buffer` argument passed to [setVertexBuffer()](Web-API-GPURenderPassEncoder-setVertexBuffer--ae80d69dfe.md).                                                                                                                                                                                  | 0x0020     | 32             |

## Examples

```js
const output = device.createBuffer({
  size: BUFFER_SIZE,
  usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_SRC,
});

console.log(output.usage); // 132

const stagingBuffer = device.createBuffer({
  size: BUFFER_SIZE,
  usage: GPUBufferUsage.MAP_READ | GPUBufferUsage.COPY_DST,
});

console.log(stagingBuffer.usage); // 9
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/usage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/usage)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
