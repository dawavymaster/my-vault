---
title: 'MDN — GPUQueue: writeTexture() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeTexture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: aa42e3aabfafb9050c4293f8ca9f857f4649ecf829560e18e4f21e04c1980106
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 714
---

# MDN — GPUQueue: writeTexture() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) · [GPUTexture: usage property](Web-API-GPUTexture-usage--cf399094dd.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeTexture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/writetexture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/writetexture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUQueue.writeTexture`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`writeTexture()`** method of the
[GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) interface writes a provided data source into a given [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).

This is a convenience function, which provides an alternative to setting texture data via buffer mapping and buffer-to-texture copies. It lets the user agent determine the most efficient way to copy the data over.

## Syntax

```js-nolint
writeTexture(destination, data, dataLayout, size)
```

### Parameters

- `destination`
  - : An object defining the texture subresource and origin to write the data source to, which can take the following properties:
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

- `data`
  - : An object representing the data source to write into the [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md). This can be an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md).
- `dataLayout`
  - : An object that defines the layout of the content contained in `data`. Possible values are:
    - `offset` *[optional]*
      - : The offset, in bytes, from the beginning of `data` to the start of the image data to be copied. If omitted, `offset` defaults to 0.
    - `bytesPerRow` *[optional]*
      - : A number representing the stride, in bytes, between the start of each block row (i.e., a row of complete texel blocks) and the subsequent block row. This is required if there are multiple block rows (i.e., the copy height or depth is more than one block).
    - `rowsPerImage` *[optional]*
      - : The number of block rows per single image of the texture. `bytesPerRow` &times; `rowsPerImage` will give you the stride, in bytes, between the start of each complete image. This is required if there are multiple images to copy.
- `size`
  - : An object or array specifying the extent of the copy — the far corner of the texture region to write the data to. Together with `destination.origin`, this defines the full extent of the region to copy to. See `destination.origin` for examples of the object/array structure.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`writeTexture()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) becomes invalid:

- `mipLevel` is less than the destination [GPUTexture.mipLevelCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/mipLevelCount).
- `origin.x` is a multiple of the texel block width of the destination [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- `origin.y` is a multiple of the texel block height of the destination [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- If the destination [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format) is a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) or [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is more than 1, the subresource size is equal to `size`.
- The destination [GPUTexture.usage](Web-API-GPUTexture-usage--cf399094dd.md) includes the `GPUTextureUsage.COPY_DST` flag.
- The destination [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is 1.
- `destination.origin.x` + the `destination` [GPUTexture.width](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/width) is less than or equal to the width of the subresource to write to the `destination` [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).
- `destination.origin.y` + the `destination` [GPUTexture.height](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/height) is less than or equal to the height of the subresource to write to the `destination` [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).
- `destination.origin.z` + the `destination` [GPUTexture.depthOrArrayLayers](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/depthOrArrayLayers) is less than or equal to the depthOrArrayLayers of the subresource to write to the `destination` [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).
- The `destination` [GPUTexture.width](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/width) is a multiple of the texel block width of the destination [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- The `destination` [GPUTexture.height](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/height) is a multiple of the texel block height of the destination [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- `destination.aspect` refers to a single aspect of the destination [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- That aspect is a valid image copy destination according to [depth-or-stencil formats](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format).
- The `destination` is otherwise compatible with the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).

## Examples

In [Efficiently rendering glTF models](https://toji.dev/webgpu-gltf-case-study/), a function is defined for creating a solid color texture:

```js
function createSolidColorTexture(r, g, b, a) {
  const data = new Uint8Array([r * 255, g * 255, b * 255, a * 255]);
  const texture = device.createTexture({
    size: { width: 1, height: 1 },
    format: "rgba8unorm",
    usage: GPUTextureUsage.TEXTURE_BINDING | GPUTextureUsage.COPY_DST,
  });
  device.queue.writeTexture({ texture }, data, {}, { width: 1, height: 1 });
  return texture;
}
```

This can be used to define standard textures for use in material libraries:

```js
const opaqueWhiteTexture = createSolidColorTexture(1, 1, 1, 1);
const transparentBlackTexture = createSolidColorTexture(0, 0, 0, 0);
const defaultNormalTexture = createSolidColorTexture(0.5, 0.5, 1, 1);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeTexture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeTexture)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
