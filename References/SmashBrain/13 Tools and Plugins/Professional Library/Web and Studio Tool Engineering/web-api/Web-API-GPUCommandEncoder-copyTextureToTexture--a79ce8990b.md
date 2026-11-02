---
title: 'MDN — GPUCommandEncoder: copyTextureToTexture() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToTexture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: eaf3bc743b31e38a5bf61730655c8e465eb376b0418761b45108992979cf390a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 535
---

# MDN — GPUCommandEncoder: copyTextureToTexture() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) · [GPUTexture: usage property](Web-API-GPUTexture-usage--cf399094dd.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToTexture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/copytexturetotexture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpucommandencoder/copytexturetotexture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUCommandEncoder.copyTextureToTexture`

## Reference text

*[secure context required]*

The **`copyTextureToTexture()`** method of the
[GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) interface encodes a command that copies data from one [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) to another.

## Syntax

```js-nolint
copyTextureToTexture(source, destination, copySize)
```

### Parameters

- `source`
  - : An object (see [Copy texture object structure](#copy_texture_object_structure)) defining the texture to copy the data from. Combined with `copySize`, this defines the region of the source texture subresource.
- `destination`
  - : An object (see [Copy texture object structure](#copy_texture_object_structure)) defining the texture to write the data to. Combined with `copySize`, this defines the region of the destination texture subresource.
- `copySize`
  - : An object or array specifying the width, height, and depth/array layer count of the copied data. The width value must always be specified, while the height and depth/array layer count values are optional and will default to 1 if omitted.

    For example, you can pass an array `[16, 16, 2]`, or its equivalent object `{ width: 16, height: 16, depthOrArrayLayers: 2 }`.

### Copy texture object structure

A copy texture object has the following structure:

- `aspect` *[optional]*
  - : An enumerated value defining which aspects of the texture to copy the data from/to. Possible values are:
    - `"all"`
      - : All available aspects of the texture format will be copied from/to, which can mean all or any of color, depth, and stencil, depending on what kind of format you are dealing with.
    - `"depth-only"`
      - : Only the depth aspect of a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) will be copied from/to.
    - `"stencil-only"`
      - : Only the stencil aspect of a depth-or-stencil format will be copied from/to.

    If omitted, `aspect` takes a value of `"all"`.

- `mipLevel` *[optional]*
  - : A number representing the mip-map level of the texture to copy the data from/to. If omitted, `mipLevel` defaults to 0.
- `origin` *[optional]*
  - : An object or array specifying the origin of the copy/destination — the minimum corner of the texture region to copy the data from/to. Together with `size`, this defines the full extent of the region to copy from/to. The `x`, `y`, and `z` values default to 0 if any of all of `origin` is omitted.

    For example, you can pass an array like `[0, 0, 0]`, or its equivalent object `{ x: 0, y: 0, z: 0 }`.

- `texture`
  - : A [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) object representing the texture to copy the data from/to.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Validation

The following criteria must be met when calling **`copyTextureToTexture()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUCommandEncoder](Web-API-GPUCommandEncoder--dfbb060bb2.md) becomes invalid.

For the `source`:

- The `source`'s [GPUTexture.usage](Web-API-GPUTexture-usage--cf399094dd.md) includes the `GPUTextureUsage.COPY_SRC` flag.

For the `destination`:

- The `destination`'s [GPUTexture.usage](Web-API-GPUTexture-usage--cf399094dd.md) includes the `GPUTextureUsage.COPY_DST` flag.

For `source` and `destination`:

- `mipLevel` is less than the [GPUTexture.mipLevelCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/mipLevelCount).
- `origin.x` is a multiple of the texel block width of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- `origin.y` is a multiple of the texel block height of the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).
- The source and destination `texture` [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format)s are copy-compatible.
- The source and destination `texture` [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount)s are equal.
- If the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format) is a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) or [GPUTexture.sampleCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/sampleCount) is more than 1, the subresource size is equal to `size`.
- If the [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format) is a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format), the `source` and `destination` `aspect`s both refer to all aspects of their respective textures' [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format)s.
- The `texture` is compatible with the `copySize`.
- The sets of subresources defined by `source` combined with `copySize`, and `destination` combined with `copySize`, are disjoint.

## Examples

```js
commandEncoder.copyTextureToTexture(
  {
    texture: sourceTexture,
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToTexture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUCommandEncoder/copyTextureToTexture)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
