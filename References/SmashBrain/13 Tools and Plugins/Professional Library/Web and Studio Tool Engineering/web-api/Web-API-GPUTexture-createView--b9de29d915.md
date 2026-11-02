---
title: 'MDN — GPUTexture: createView() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/createView
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c5f0fa318f6aac780def0b47f8bb9e260a38e3f1d46d5bca5ac5e6a73fb1582
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1081
---

# MDN — GPUTexture: createView() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUAdapter: requestDevice() method](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) · [GPUCommandEncoder: beginRenderPass() method](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroup() method](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) · [GPUDevice: createTexture() method](Web-API-GPUDevice-createTexture--3b462893a9.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/createView) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gputexture/createview/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gputexture/createview/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUTexture.createView`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createView()`** method of the
[GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) interface creates a [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView) representing a specific view of the `GPUTexture`.

## Syntax

```js-nolint
createView()
createView(descriptor)
```

### Parameters

- `descriptor` *[optional]*
  - : An object containing the following properties:
    - `arrayLayerCount` *[optional]*
      - : A number defining how many array layers are accessible to the view, starting with the `baseArrayLayer` value.

        If `arrayLayerCount` is omitted, it is given a value as follows:
        - If `dimension` is `"1d"`, `"2d"`, or `"3d"`, `arrayLayerCount` is 1.
        - If `dimension` is `"cube"`, `arrayLayerCount` is 6.
        - If `dimension` is `"2d-array"`, or `"cube-array"`, `arrayLayerCount` is [GPUTexture.depthOrArrayLayers](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/depthOrArrayLayers) - `baseArrayLayer`.

    - `aspect` *[optional]*
      - : An enumerated value specifying which aspect(s) of the texture are accessible to the texture view. Possible values are:
        - `"all"`
          - : All available aspects of the texture format will be accessible to the view, which can mean all or any of color, depth, and stencil, depending on what kind of format you are dealing with.
        - `"depth-only"`
          - : Only the depth aspect of a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format) will be accessible to the view.
        - `"stencil-only"`
          - : Only the stencil aspect of a depth-or-stencil format will be accessible to the view.

        If omitted, `aspect` takes a value of `"all"`.

    - `baseArrayLayer` *[optional]*
      - : A number defining the index of the first array layer accessible to the view. If omitted, `baseArrayLayer` takes a value of 0.
    - `baseMipLevel` *[optional]*
      - : A number representing the first (most detailed) mipmap level accessible to the view. If omitted, `baseMipLevel` takes a value of 0.
    - `dimension` *[optional]*
      - : An enumerated value specifying the format to view the texture as. Possible values are:
        - `"1d"`: The texture is viewed as a one-dimensional image.
        - `"2d"`: The texture is viewed as a single two-dimensional image.
        - `"2d-array"`: The texture is viewed as an array of two-dimensional images.
        - `"cube"`: The texture is viewed as a cubemap. The view has 6 array layers, corresponding to the `[+X, -X, +Y, -Y, +Z, -Z]` faces of the cube. Sampling is done seamlessly across the faces of the cubemap.
        - `"cube-array"`: The texture is viewed as a packed array of N cubemaps, each with 6 array layers corresponding to the `[+X, -X, +Y, -Y, +Z, -Z]` faces of the cube. Sampling is done seamlessly across the faces of the cubemaps.
        - `"3d"`: The texture is viewed as a three-dimensional image.

        If `dimension` is omitted, it is given a value as follows:
        - If [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"1d"`, `dimension` is `"1d"`.
        - If [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"2d"` and [GPUTexture.depthOrArrayLayers](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/depthOrArrayLayers) is 1, `dimension` is `"2d"`.
        - If [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"2d"` and [GPUTexture.depthOrArrayLayers](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/depthOrArrayLayers) is more than 1, `dimension` is `"2d-array"`.
        - If [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"3d"`, `dimension` is `"3d"`.

    - `format` *[optional]*
      - : An enumerated value specifying the format of the texture view. See the [Texture formats](https://gpuweb.github.io/gpuweb/#enumdef-gputextureformat) section of the specification for all the possible values.

        If `format` is omitted, it will be given a value as follows:
        - If `aspect` is `"depth-only"` or `"stencil-only"`, and [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format) is a [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format), `format` will be set equal to the appropriate [aspect-specific format](https://gpuweb.github.io/gpuweb/#aspect-specific-format).
        - Otherwise it will be set equal to [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format).

    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `mipLevelCount` *[optional]*
      - : A number defining how many mipmap levels are accessible to the view, starting with the `baseMipLevel` value.

        If `mipLevelCount` is omitted, it will be given a value of [GPUTexture.mipLevelCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/mipLevelCount) - `baseMipLevel`.

    - `swizzle` *[optional]*
      - : A string containing four characters. The position of each character maps to the texture view's red, green, blue, and alpha channel values, respectively. The value of each character specifies the value each of those channels will take when the view is accessed by a shader. Possible values are:
        - `r`
          - : The texture's red channel value.
        - `g`
          - : The texture's green channel value.
        - `b`
          - : The texture's blue channel value.
        - `a`
          - : The texture's alpha channel value.
        - `0`
          - : Enforces a value of `0`.
        - `1`
          - : Enforces a value of `1`.

        For example, `swizzle: "grba"` would result in the texture's red and green channel values being swapped when a shader accesses the view. Texture component swizzle allows developers to optimize performance, correct component ordering mismatches, and reuse shader code across various texture formats when sampling textures.

        > [!NOTE]
        > To use the `swizzle` property, you must enable the `texture-component-swizzle` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) in your [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) by specifying it in the `requiredFeatures` array of the [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) descriptor. If this feature is not enabled, the `swizzle` property will have no effect.

    - `usage` *[optional]*
      - : A set of [bitwise flags](https://developer.mozilla.org/en-US/docs/Glossary/bitwise%20flags) representing a subset of the source texture's usage flags (available in the [GPUTexture.usage](Web-API-GPUTexture-usage--cf399094dd.md) property) that are compatible with the chosen view format. This can be used to restrict the allowed view usage in cases where the view format is incompatible with certain usages. The available usage flags are listed in the [`GPUTexture.usage` value table](Web-API-GPUTexture-usage--cf399094dd.md).

        The default value is `0`, which represents the source texture's full set of usage flags. If the view's [`format`](#format) doesn't support all of the texture's usages, the default will fail, and the view's usage must be specified explicitly.

### Return value

A [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView) object instance.

### Validation

The following criteria must be met when calling **`createView()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView) object is returned:

- If `aspect` is `"all"`, `format` is equal to [GPUTexture.format](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/format), or one of the `viewFormats` specified in the originating [GPUDevice.createTexture()](Web-API-GPUDevice-createTexture--3b462893a9.md) call's descriptor object.
- If `aspect` is `"depth-only"` or `"stencil-only"`, `format` is equal to the appropriate [aspect-specific format](https://gpuweb.github.io/gpuweb/#aspect-specific-format) of the [depth-or-stencil format](https://gpuweb.github.io/gpuweb/#combined-depth-stencil-format).
- `mipLevelCount` is greater than 0.
- `mipLevelCount` + `baseMipLevel` is less than or equal to [GPUTexture.mipLevelCount](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/mipLevelCount).
- `arrayLayerCount` is greater than 0.
- `arrayLayerCount` + `baseArrayLayer` is less than or equal to [GPUTexture.depthOrArrayLayers](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/depthOrArrayLayers) if [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"2d"`, or less than or equal to 1 if [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"1d"` or `"3d"`.
- If `sampleCount` is greater than 1, `dimension` is `"2d"`.
- If `dimension` is:
  - `"1d"`
    - [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"1d"`
    - `arrayLayerCount` is 1
  - `"2d"`
    - [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"2d"`
    - `arrayLayerCount` is 1
  - `"2d-array"`
    - [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"2d"`
  - `"cube"`
    - [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"2d"`
    - `arrayLayerCount` is 6
    - [GPUTexture.width](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/width) is equal to [GPUTexture.height](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/height)
  - `"cube-array"`
    - [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"2d"`
    - `arrayLayerCount` is a multiple of 6
    - [GPUTexture.width](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/width) is equal to [GPUTexture.height](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/height)
  - `"3d"`
    - [GPUTexture.dimension](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/dimension) is `"3d"`
    - `arrayLayerCount` is 1
- The view's [`format`](#format) supports all of the usages specified in the [`usage`](#usage) property.

## Examples

### Typical `createView()` usage

In the WebGPU Samples [Cubemap demo](https://webgpu.github.io/webgpu-samples/samples/cubemap/), you will see multiple examples of how `createView()` is used, both as to create a view `resource` for a [GPUDevice.createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) call, and to provide a `view` in the `depthStencilAttachment` object of a [GPUCommandEncoder.beginRenderPass()](Web-API-GPUCommandEncoder-beginRenderPass--d7f1bdc286.md) descriptor.

```js
const uniformBindGroup = device.createBindGroup({
  layout: pipeline.getBindGroupLayout(0),
  entries: [
    {
      binding: 0,
      resource: {
        buffer: uniformBuffer,
        offset: 0,
        size: uniformBufferSize,
      },
    },
    {
      binding: 1,
      resource: sampler,
    },
    {
      binding: 2,
      resource: cubemapTexture.createView({
        dimension: "cube",
      }),
    },
  ],
});

const renderPassDescriptor: GPURenderPassDescriptor = {
  colorAttachments: [
    {
      view: undefined, // Assigned later
      loadOp: "clear",
      storeOp: "store",
    },
  ],
  depthStencilAttachment: {
    view: depthTexture.createView(),

    depthClearValue: 1.0,
    depthLoadOp: "clear",
    depthStoreOp: "store",
  },
};

// …

const commandEncoder = device.createCommandEncoder();
const passEncoder = commandEncoder.beginRenderPass(renderPassDescriptor);

// …
```

### `createView()` with usage restriction

In this snippet, we create a texture and then create a view that has its usage restricted via the `usage` property.

```js
const texture = myDevice.createTexture({
  size: [4, 4],
  format: "rgba8unorm",
  usage:
    GPUTextureUsage.RENDER_ATTACHMENT |
    GPUTextureUsage.TEXTURE_BINDING |
    GPUTextureUsage.STORAGE_BINDING,
  viewFormats: ["rgba8unorm-srgb"],
});

const view = texture.createView({
  format: "rgba8unorm-srgb",
  usage: GPUTextureUsage.RENDER_ATTACHMENT, // Restrict allowed usage
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/createView)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUTexture/createView)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
