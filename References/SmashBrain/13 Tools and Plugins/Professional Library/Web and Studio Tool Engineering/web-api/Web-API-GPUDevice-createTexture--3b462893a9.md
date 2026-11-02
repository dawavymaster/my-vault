---
title: 'MDN — GPUDevice: createTexture() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createTexture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a85221ff5400d3f33b45fd61cc167c21f082f2108c7cdf6bbd16ed49be2799b9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1465
---

# MDN — GPUDevice: createTexture() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Bitwise flags](../glossary/Glossary-Bitwise_flags--401147445f.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroupLayout() method](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md) · [GPUQueue: copyExternalImageToTexture() method](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createTexture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createtexture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createtexture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createTexture`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createTexture()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) in which to store 1D, 2D, or 3D arrays of data, such as images, to use in GPU rendering operations.

## Syntax

```js-nolint
createTexture(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `dimension` *[optional]*
      - : An enumerated value indicating the dimension level of the texture. Possible values are:
        - `"1d"`: The texture is one-dimensional.
        - `"2d"`: The texture is two-dimensional or an array of two-dimensional layers.
        - `"3d"`: The texture is three-dimensional.

        `dimension` defaults to `"2d"` if the value is omitted.

    - `format`
      - : An enumerated value specifying the format of the texture. See the [Texture formats](https://gpuweb.github.io/gpuweb/#enumdef-gputextureformat) section of the specification for all the possible values.

        > [!NOTE]
        >
        > - The `depth32float-stencil8` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled to create `depth32float-stencil8`-format [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md)s.
        > - The `texture-compression-bc` feature needs to be enabled to create two-dimensional (`dimension: "2d"`) BC compressed `GPUTexture`s: `bc1-rgba-unorm`, `bc1-rgba-unorm-srgb`, `bc2-rgba-unorm`, `bc2-rgba-unorm-srgb`, `bc3-rgba-unorm`, `bc3-rgba-unorm-srgb`, `bc4-r-unorm`, `bc4-r-snorm`, `bc5-rg-unorm`, `bc5-rg-snorm`, `bc6h-rgb-ufloat`, `bc6h-rgb-float`, `bc7-rgba-unorm`, and `bc7-rgba-unorm-srgb` formats.
        > - The `texture-compression-bc` and `texture-compression-bc-sliced-3d` features need to be enabled to create three-dimensional BC compressed `GPUTexture`s (the same `format` values specified in the previous bullet, but with `dimension` set to `3d`).
        > - The `texture-compression-astc` feature needs to be enabled to create two-dimensional (`dimension: "2d"`) ASTC compressed `GPUTexture`s: `astc-4x4-unorm`, `astc-4x4-unorm-srgb`, `astc-5x4-unorm`, `astc-5x4-unorm-srgb`, `astc-5x5-unorm`, `astc-5x5-unorm-srgb`, `astc-6x5-unorm`, `astc-6x5-unorm-srgb`, `astc-6x6-unorm`, `astc-6x6-unorm-srgb`, `astc-8x5-unorm`, `astc-8x5-unorm-srgb`, `astc-8x6-unorm`, `astc-8x6-unorm-srgb`, `astc-8x8-unorm`, `astc-8x8-unorm-srgb`, `astc-10x5-unorm`, `astc-10x5-unorm-srgb`, `astc-10x6-unorm`, `astc-10x6-unorm-srgb`, `astc-10x8-unorm`, `astc-10x8-unorm-srgb`, `astc-10x10-unorm`, `astc-10x10-unorm-srgb`, `astc-12x10-unorm`, `astc-12x10-unorm-srgb`, `astc-12x12-unorm`, and `astc-12x12-unorm-srgb` formats.
        > - The `texture-compression-astc` and `texture-compression-astc-sliced-3d` features need to be enabled to create three-dimensional BC compressed `GPUTexture`s (the same `format` values specified in the previous bullet, but with `dimension` set to `3d`).
        > - The `texture-compression-etc2` feature needs to be enabled to create two-dimensional ETC2 compressed `GPUTexture`s: `etc2-rgb8unorm`, `etc2-rgb8unorm-srgb`, `etc2-rgb8a1unorm`, `etc2-rgb8a1unorm-srgb`, `etc2-rgba8unorm`, `etc2-rgba8unorm-srgb`, `eac-r11unorm`, `eac-r11snorm`, `eac-rg11unorm`, and `eac-rg11snorm` formats.
        > - See the [Tier 1 and Tier 2 texture formats](#tier_1_and_tier_2_texture_formats) section for more information about those texture format sets and the requirements to create them.

    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `mipLevelCount` *[optional]*
      - : A number specifying the number of mip levels the texture will contain. If omitted, this defaults to 1.
    - `sampleCount` *[optional]*
      - : A number specifying the texture's sample count. To be valid, the value must be 1 or 4. If omitted, this defaults to 1. A value higher than 1 indicates a multi-sampled texture.
    - `size`
      - : An object or array specifying the width, height, and depth/array layer count of the texture. The width value must always be specified, while the height and depth/array layer count values are optional and will default to 1 if omitted.

        For example, you can pass an array like `[16, 16, 2]`, or its equivalent object `{ width: 16, height: 16, depthOrArrayLayers: 2 }`.

    - `usage`
      - : The [bitwise flags](../glossary/Glossary-Bitwise_flags--401147445f.md) representing the allowed usages for the `GPUTexture`. The possible values are in the [`GPUTexture.usage` value table](Web-API-GPUTexture-usage--cf399094dd.md).

        Note that multiple possible usages can be specified by separating values with [bitwise OR](../web-javascript/Web-JavaScript-Reference-Operators-Bitwise_OR--712870fc22.md), for example: `GPUTextureUsage.COPY_DST | GPUTextureUsage.RENDER_ATTACHMENT`.

        > [!NOTE]
        >
        > - The `bgra8unorm-storage` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled to specify `STORAGE_BINDING` usage for a `bgra8unorm`-[`format`](#format) [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md).
        > - The `rg11b10ufloat-renderable` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled to specify `RENDER_ATTACHMENT` usage for a `rg11b10ufloat`-[`format`](#format) [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md), as well as its blending and multisampling.

    - `viewFormats` *[optional]*
      - : An array of enumerated values specifying other [texture formats](https://gpuweb.github.io/gpuweb/#enumdef-gputextureformat) permitted when calling [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) on this texture, in addition to the texture format specified in its `format` value.

### Return value

A [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) object instance.

### Validation

The following criteria must be met when calling **`createTexture()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) object is returned:

- A valid `usage` is specified.
- The values specified in `size` (width, height, or depth/array layer count) are greater than 0.
- `mipLevelCount` is greater than 0.
- `sampleCount` is equal to 1 or 4.
- If `dimension` is set to `"1d"`:
  - The `size` width value is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxTextureDimension1D` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
  - The `size` height and depth/array layer count values are equal to 1.
  - The `sampleCount` is equal to 1.
  - The `format` is not equal to a [compressed format](https://gpuweb.github.io/gpuweb/#compressed-format) or [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#depth-or-stencil-format).
- If `dimension` is set to `"2d"`:
  - The `size` width and height values are less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxTextureDimension2D` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
  - The `size` depth/array layer count value is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxTextureArrayLayers` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- If `dimension` is set to `"3d"`:
  - The `size` width, and height, and depth/array layer count values are less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxTextureDimension3D` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
  - The `sampleCount` value is equal to 1.
  - The `format` is not equal to a [compressed format](https://gpuweb.github.io/gpuweb/#compressed-format) or [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#depth-or-stencil-format).
- The `size` width value is a multiple of the [texel block width](https://gpuweb.github.io/gpuweb/#texel-block-width).
- The `size` height value is a multiple of the [texel block height](https://gpuweb.github.io/gpuweb/#texel-block-height).
- If `sampleCount` is greater than 1:
  - `mipLevelCount` is equal to 1.
  - The `size` depth/array layer count value is equal to 1.
  - `usage` includes the `GPUTextureUsage.RENDER_ATTACHMENT` flag.
  - `usage` does not include the `GPUTextureUsage.STORAGE_BINDING` flag.
  - The specified format supports multi-sampling.
- The `mipLevelCount` value is less than or equal to the [maximum miplevel count](https://gpuweb.github.io/gpuweb/#abstract-opdef-maximum-miplevel-count).
- The formats specified in `format` and `viewFormats` are [compatible](https://gpuweb.github.io/gpuweb/#texture-view-format-compatible) with one another.
- If `usage` includes the `GPUTextureUsage.RENDER_ATTACHMENT` flag:
  - `format` is a renderable format (meaning a color renderable format, or a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#depth-or-stencil-format)).
  - `dimension` is set to `"2d"`.
- If `usage` includes the `GPUTextureUsage.STORAGE_BINDING` flag:
  - The specified `format` includes the `STORAGE_BINDING` capability (see the [Plain color formats](https://gpuweb.github.io/gpuweb/#plain-color-formats) table for reference).
- If `usage` includes the `GPUTextureUsage.TRANSIENT_ATTACHMENT` flag:
  - `usage` is equal to `TRANSIENT_ATTACHMENT | RENDER_ATTACHMENT`.
  - `dimension` is equal to `"2d"`.
  - `mipLevelCount` is equal to `1`.
  - `size.depthOrArrayLayers` is equal to `1`.

## Tier 1 and Tier 2 texture formats

This section describes the WebGPU Tier1 and Tier2 texture formats.

### Tier 1

The Tier 1 set of texture formats is designed to allow developers to port existing content to the web without needing to rewrite it to use WebGPU's lower-level capabilities. To use this set, enable the `texture-formats-tier1` feature (see [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)).

Enabling this feature allows:

- Using the following [`formats`](#format) with [`usages`](#usage) of `RENDER_ATTACHMENT` (including blendable and multisampling capabilities) and `STORAGE_BINDING` (with `read-only` and `write-only` [`access`](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)):
  - `r16unorm`
  - `r16snorm`
  - `rg16unorm`
  - `rg16snorm`
  - `rgba16unorm`
  - `rgba16snorm`
- Using the following [`formats`](#format) with the `RENDER_ATTACHMENT` [`usage`](#usage) (including blendable and multisampling capabilities):
  - `r8snorm`
  - `rg8snorm`
  - `rgba8snorm`
- Using the following [`formats`](#format) with the `STORAGE_BINDING` [`usage`](#usage) (with `read-only` and `write-only` [`access`](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)):
  - `r8unorm`
  - `r8snorm`
  - `r8uint`
  - `r8sint`
  - `rg8unorm`
  - `rg8snorm`
  - `rg8uint`
  - `rg8sint`
  - `r16uint`
  - `r16sint`
  - `r16float`
  - `rg16uint`
  - `rg16sint`
  - `rg16float`
  - `rgb10a2uint`
  - `rgb10a2unorm`
  - `rg11b10ufloat`
- Using the following `GPUTexture` formats in the destination [`texture`](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md) of [GPUQueue.copyExternalImageToTexture()](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md) calls:
  - `r16unorm`
  - `rg16unorm`
  - `rgba16unorm`

> [!NOTE]
> Enabling the `texture-formats-tier1` feature automatically enables the `rg11b10ufloat-renderable` feature, which allows the `rg11b10ufloat` texture to be used with the `RENDER_ATTACHMENT` usage, including blending and multisampling.

### Tier2

The Tier 2 set of texture formats supports storage texture formats that don't have support in "core" WebGPU, and are required for advanced usage. To use this set, enable the `texture-formats-tier2` feature (see [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)).

Enabling this feature allows using the following [`formats`](#format) with the `STORAGE_BINDING` [`usage`](#usage) (with `read-write` [`access`](Web-API-GPUDevice-createBindGroupLayout--a6ed1a1322.md)):

- `r8unorm`
- `r8uint`
- `r8sint`
- `rgba8unorm`
- `rgba8uint`
- `rgba8sint`
- `r16uint`
- `r16sint`
- `r16float`
- `rgba16uint`
- `rgba16sint`
- `rgba16float`
- `rgba32uint`
- `rgba32sint`
- `rgba32float`

> [!NOTE]
> Enabling the `texture-formats-tier2` feature automatically enables the `rg11b10ufloat-renderable` and `texture-formats-tier1` features.

## Examples

In the WebGPU samples [Textured Cube sample](https://webgpu.github.io/webgpu-samples/samples/texturedCube/), a texture to use on the faces of a cube is created by:

- Loading the image into an [HTMLImageElement](Web-API-HTMLImageElement--8230010f7f.md) and creating an image bitmap using [createImageBitmap()](Web-API-Window-createImageBitmap--1065e2af18.md).
- Creating a new texture using `createTexture()`.
- Copying the image bitmap into the texture using [GPUQueue.copyExternalImageToTexture()](Web-API-GPUQueue-copyExternalImageToTexture--423aa5b3e9.md).

```js
// …

let cubeTexture;

{
  const img = document.createElement("img");
  img.src = new URL(
    "../../../assets/img/Di-3d.png",
    import.meta.url,
  ).toString();
  await img.decode();
  const imageBitmap = await createImageBitmap(img);

  cubeTexture = device.createTexture({
    size: [imageBitmap.width, imageBitmap.height, 1],
    format: "rgba8unorm",
    usage:
      GPUTextureUsage.TEXTURE_BINDING |
      GPUTextureUsage.COPY_DST |
      GPUTextureUsage.RENDER_ATTACHMENT,
  });
  device.queue.copyExternalImageToTexture(
    { source: imageBitmap },
    { texture: cubeTexture },
    [imageBitmap.width, imageBitmap.height],
  );
}

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createTexture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createTexture)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
