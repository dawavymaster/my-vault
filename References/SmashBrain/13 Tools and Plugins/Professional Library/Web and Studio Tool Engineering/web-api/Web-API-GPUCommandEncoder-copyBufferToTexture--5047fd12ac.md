---
title: 'MDN — GPUCommandEncoder: copyBufferToTexture() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyBufferToTexture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c275ddddb614417b38c9d55701e13fb5fb93d36065e82f5464e1fc8fe848f652
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 619
---

# MDN — GPUCommandEncoder: copyBufferToTexture() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) · [GPUTexture: usage property](Web-API-GPUTexture-usage--cf399094dd.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyBufferToTexture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/copybuffertotexture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/copybuffertotexture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUCommandEncoder.copyBufferToTexture`

## Reference text

*[secure context required]*

The **`copyBufferToTexture()`** method of the
[GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) interface encodes a command that copies data from a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) to a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).

## Syntax

```js-nolint
copyBufferToTexture(source, destination, copySize)
```

### Parameters

- `source`
  - : An object that defines the buffer to copy from, plus the layout of the data in the buffer to be copied to the texture. Combined with `copySize`, it defines the region of the source buffer. `source` can take the following properties:
    - `buffer`
      - : The [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) to copy from.
    - `offset` *[optional]*
      - : The offset, in bytes, from the beginning of `data` to the start of the image data to be copied. If omitted, `offset` defaults to 0.
    - `bytesPerRow` *[optional]*
      - : A number representing the stride, in bytes, between the start of each block row (i.e., a row of complete texel blocks) and the subsequent block row. This is required if there are multiple block rows (i.e., the copy height or depth is more than one block).
    - `rowsPerImage` *[optional]*
      - : The number of block rows per single image inside the data. `bytesPerRow` &times; `rowsPerImage` will give you the stride, in bytes, between the start of each complete image. This is required if there are multiple images to copy.
- `destination`
  - : An object defining the texture to write the data to. Combined with `copySize`, defines the region of the destination texture subresource. `destination` can take the following properties:
    - `aspect` *[optional]*
      - : An enumerated value defining which aspects of the texture to write the data to. Possible values are:
        - `"all"`
          - : All available aspects of the texture format will be written to, which can mean all or any of color, depth, and stencil, depending on what kind of format you are dealing with.
        - `"depth-only"`
          - : Only the depth aspect of a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) will be written to.
        - `"stencil-only"`
          - : Only the stencil aspect of a depth-or-stencil format will be written to.

        If omitted, `aspect` takes a value of `"all"`.

    - `mipLevel` *[optional]*
      - : A number representing the mip-map level of the texture to write the data to. If omitted, `mipLevel` defaults to 0.
    - `origin` *[optional]*
      - : An object or array specifying the origin of the copy — the minimum corner of the texture region to write the data to. Together with `size`, this defines the full extent of the region to copy to. The `x`, `y`, and `z` values default to 0 if any of all of `origin` is omitted.

        For example, you can pass an array like `[0, 0, 0]`, or its equivalent object `{ x: 0, y: 0, z: 0 }`.

    - `texture`
      - : A [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) object representing the texture to write the data to.

- `copySize`
  - : An object or array specifying the width, height, and depth/array layer count of the copied data. The width value must always be specified, while the height and depth/array layer count values are optional and will default to 1 if omitted.

    For example, you can pass an array `[16, 16, 2]`, or its equivalent object `{ width: 16, height: 16, depthOrArrayLayers: 2 }`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`copyBufferToTexture()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) becomes invalid.

For the `source`:

- `source.bytesPerRow` is a multiple of 256.
- The `source.buffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) includes the `GPUBufferUsage.COPY_SRC` flag.

For the `destination`:

- `mipLevel` is less than the [GPUTexture.mipLevelCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/mipLevelCount).
- `origin.x` is a multiple of the texel block width of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- `origin.y` is a multiple of the texel block height of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- If the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format) is a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) or [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is more than 1, the subresource size is equal to `size`.
- The `destination`'s [GPUTexture.usage](Web-API-GPUTexture-usage--cf399094dd.md) includes the `GPUTextureUsage.COPY_DST` flag.
- The `destination`'s [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is 1.
- `destination.aspect` refers to a single aspect of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- That aspect is a valid image copy destination according to [depth-or-stencil formats](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format).
- The `destination` is compatible with the `copySize`.

## Examples

```js
commandEncoder.copyBufferToTexture(
  {
    buffer: sourceBuffer,
  },
  {
    texture: destinationTexture,
  },
  {
    width: 16,
    height: 16,
    depthOrArrayLayers: 2,
  },
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyBufferToTexture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyBufferToTexture)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
