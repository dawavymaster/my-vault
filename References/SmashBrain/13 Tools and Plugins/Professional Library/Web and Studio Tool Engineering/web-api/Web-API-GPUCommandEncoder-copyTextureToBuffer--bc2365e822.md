---
title: 'MDN — GPUCommandEncoder: copyTextureToBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4bc0505627bcb7afc3ee5fe08d5db92ce6b59587bd2db55671283d64bd391b04
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 614
---

# MDN — GPUCommandEncoder: copyTextureToBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) · [GPUTexture: usage property](Web-API-GPUTexture-usage--cf399094dd.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/copytexturetobuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/copytexturetobuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUCommandEncoder.copyTextureToBuffer`

## Reference text

*[secure context required]*

The **`copyTextureToBuffer()`** method of the
[GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) interface encodes a command that copies data from a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) to a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).

## Syntax

```js-nolint
copyTextureToBuffer(source, destination, copySize)
```

### Parameters

- `source`
  - : An object defining the texture to copy the data from. Combined with `copySize`, defines the region of the source texture subresource. `source` can take the following properties:
    - `aspect` *[optional]*
      - : An enumerated value defining which aspects of the texture to copy the data from. Possible values are:
        - `"all"`
          - : All available aspects of the texture format will be copied from, which can mean all or any of color, depth, and stencil, depending on what kind of format you are dealing with.
        - `"depth-only"`
          - : Only the depth aspect of a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) will be copied from.
        - `"stencil-only"`
          - : Only the stencil aspect of a depth-or-stencil format will be copied from.

        If omitted, `aspect` takes a value of `"all"`.

    - `mipLevel` *[optional]*
      - : A number representing the mip-map level of the texture to copy the data from. If omitted, `mipLevel` defaults to 0.
    - `origin` *[optional]*
      - : An object or array specifying the origin of the copy — the minimum corner of the texture region to copy the data from. Together with `size`, this defines the full extent of the region to copy from. The `x`, `y`, and `z` values default to 0 if any of all of `origin` is omitted.

        For example, you can pass an array `[0, 0, 0]`, or its equivalent object `{ x: 0, y: 0, z: 0 }`.

    - `texture`
      - : A [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) object representing the texture to copy the data from.

- `destination`
  - : An object that defines the buffer to write to, plus the layout of the data to write to the buffer. Combined with `copySize`, it defines the region of the destination buffer. `source` can take the following properties:
    - `buffer`
      - : The [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) to write to.
    - `offset` *[optional]*
      - : The offset, in bytes, from the beginning of `data` to the start position to write the copied data to. If omitted, `offset` defaults to 0.
    - `bytesPerRow` *[optional]*
      - : A number representing the stride, in bytes, between the start of each block row (i.e., a row of complete texel blocks) and the subsequent block row. This is required if there are multiple block rows (i.e., the copy height or depth is more than one block).
    - `rowsPerImage` *[optional]*
      - : The number of block rows per single image inside the data. `bytesPerRow` &times; `rowsPerImage` will give you the stride, in bytes, between the start of each complete image. This is required if there are multiple images to copy.

- `copySize`
  - : An object or array specifying the width, height, and depth/array layer count of the copied data. The width value must always be specified, while the height and depth/array layer count values are optional and will default to 1 if omitted.

    For example, you can pass an array `[16, 16, 2]`, or its equivalent object `{ width: 16, height: 16, depthOrArrayLayers: 2 }`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`copyTextureToBuffer()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) becomes invalid.

For the `source`:

- `mipLevel` is less than the [GPUTexture.mipLevelCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/mipLevelCount).
- `origin.x` is a multiple of the texel block width of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- `origin.y` is a multiple of the texel block height of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- If the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format) is a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) or [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is more than 1, the subresource size is equal to `size`.
- The `source`'s [GPUTexture.usage](Web-API-GPUTexture-usage--cf399094dd.md) includes the `GPUTextureUsage.COPY_SRC` flag.
- The `source`'s [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is 1.
- `source.aspect` refers to a single aspect of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- That aspect is a valid image copy source according to [depth-or-stencil formats](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format).
- The `source` is compatible with the `copySize`.

For the `destination`:

- `destination.bytesPerRow` is a multiple of 256.
- The `destination.buffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) includes the `GPUBufferUsage.COPY_DST` flag.

## Examples

```js
commandEncoder.copyTextureToBuffer(
  {
    texture: sourceTexture,
  },
  {
    buffer: destinationBuffer,
  },
  {
    width: 16,
    height: 16,
    depthOrArrayLayers: 2,
  },
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToBuffer)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
