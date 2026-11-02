---
title: 'MDN — GPUTexture: usage property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/usage
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 64ce8484ca26e11f19b81411b52b90ac25f8b8ce77b530d6d694b532fee44e27
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 306
---

# MDN — GPUTexture: usage property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUCommandEncoder: copyBufferToTexture() method](Web-API-GPUCommandEncoder-copyBufferToTexture--5047fd12ac.md) · [GPUCommandEncoder: copyTextureToBuffer() method](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md) · [GPUDevice: createBindGroup() method](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) · [GPUDevice: createTexture() method](Web-API-GPUDevice-createTexture--3b462893a9.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/usage) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gputexture/usage/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gputexture/usage/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GPUTexture.usage`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`usage`** read-only property of the
[GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) interface is the [bitwise flags](https://developer.mozilla.org/en-US/docs/Glossary/bitwise%20flags) representing the allowed usages of the `GPUTexture`.

This is set via the `usage` property in the descriptor object passed into the originating [GPUDevice.createTexture()](Web-API-GPUDevice-createTexture--3b462893a9.md) call.

## Value

The bitwise flags representing the original usages set when the `GPUTexture` was first created. The returned number is the sum of decimal values representing the different flags, as seen in the table below.

| Usage flag                             | Usage description                                                                                                                                                                                                                                                                                                                               | Hex equiv. | Decimal equiv. |
| -------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | -------------- |
| `GPUTextureUsage.COPY_SRC`             | The texture can be used as the source of a copy operation, for example the source argument of a [copyTextureToBuffer()](Web-API-GPUCommandEncoder-copyTextureToBuffer--bc2365e822.md) call.                                                                                                                                                             | 0x01       | 1              |
| `GPUTextureUsage.COPY_DST`             | The texture can be used as the destination of a copy/write operation, for example the destination argument of a [copyBufferToTexture()](Web-API-GPUCommandEncoder-copyBufferToTexture--5047fd12ac.md) call.                                                                                                                                             | 0x02       | 2              |
| `GPUTextureUsage.RENDER_ATTACHMENT`    | The texture can be used as a color or depth/stencil attachment in a render pass, for example as the `view` property of the descriptor object in a [beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) call.                                                                                                                   | 0x10       | 16             |
| `GPUTextureUsage.STORAGE_BINDING`      | The texture can be bound for use as a storage texture in a shader, for example as a resource in a bind group entry when creating a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) (via [createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md)), which adheres to a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) entry with a specified storage texture binding layout. | 0x08       | 8              |
| `GPUTextureUsage.TEXTURE_BINDING`      | The texture can be bound for use as a sampled texture in a shader, for example as a resource in a bind group entry when creating a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) (via [createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md)), which adheres to a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) entry with a specified texture binding layout.         | 0x04       | 4              |
| `GPUTextureUsage.TRANSIENT_ATTACHMENT` | The texture is intended to be a temporary optimization hint, creating memory-efficient attachments that are only used within the current render pass. Related render pass operations stay in tile memory, which avoids VRAM traffic and can avoid VRAM allocation for the textures.                                                             | 0x20       | 32             |

## Examples

```js
// …

const depthTexture = device.createTexture({
  size: [canvas.width, canvas.height],
  format: "depth24plus",
  usage: GPUTextureUsage.RENDER_ATTACHMENT,
});

console.log(depthTexture.usage); // 16
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/usage)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/usage)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
