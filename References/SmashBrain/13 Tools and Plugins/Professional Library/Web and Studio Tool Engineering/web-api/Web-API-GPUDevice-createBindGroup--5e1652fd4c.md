---
title: 'MDN — GPUDevice: createBindGroup() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d308450039865d4d1c23817cdf7e07558d2e065aa86b34fcae0452dbb8f2b21a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 768
---

# MDN — GPUDevice: createBindGroup() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) · [GPUTexture: createView() method](Web-API-GPUTexture-createView--b9de29d915.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createbindgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createbindgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createBindGroup`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createBindGroup()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) based on a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) that defines a set of resources to be bound together in a group and how those resources are used in shader stages.

## Syntax

```js-nolint
createBindGroup(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `entries`
      - : An array of entry objects describing the resources to expose to the shader. There will be one for each corresponding entry described by the [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) referenced in `layout`. Each entry object has the following properties:
        - `binding`
          - : A number representing a unique identifier for this resource binding, which matches the `binding` value of a corresponding [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) entry. In addition, it matches the `n` index value of the corresponding [`@binding(n)`](https://gpuweb.github.io/gpuweb/wgsl/#attribute-binding) attribute in the shader ([GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule)) used in the related pipeline.
        - `resource`
          - : The resource to bind. This can be one of the following:
            - `GPUBufferBinding`: Wraps a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md); see [GPUBufferBinding objects](#gpubufferbinding_objects) for a definition.
            - [GPUBuffer](Web-API-GPUBuffer--a36108a734.md): Can be used directly rather than being wrapped in a `GPUBufferBinding`, provided the default [`offset`](#offset) and [`size`](#size) values are being used.
            - [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture)
            - [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView): Can be used in place of a `GPUExternalTexture` provided it is compatible (a 2D format with a single subresource, that is, [`dimension: "2d"`](Web-API-GPUTexture-createView--b9de29d915.md)).
            - [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md): Can be used in place of a `GPUTextureView`, provided a default view is desired. When used in this context, `GPUTexture` is equivalent to a `GPUTextureView` object created using a [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) call with no argument specified.
            - [GPUSampler](https://developer.mozilla.org/en-US/docs/Web/API/GPUSampler)
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `layout`
      - : The [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) that the `entries` of this bind group will conform to.

### GPUBufferBinding objects

A `GPUBufferBinding` object can contain the following properties:

- `buffer`
  - : The [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) object you want to bind.
- `offset` *[optional]*
  - : The offset, in bytes, from the beginning of the `buffer` to the beginning of the range exposed to the shader by the buffer binding. If omitted, `offset` defaults to 0.
- `size` *[optional]*
  - : The size, in bytes, of the buffer binding. If omitted, `size` will be the range starting at `offset` and ending at the end of the `buffer`. If both `offset` and `size` are omitted, the entire buffer is exposed to the shader.

### Return value

A [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) object instance.

### Validation

The following criteria must be met when calling **`createBindGroup()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) object is returned:

- The number of entries in the `layout` [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) equals the number of entry objects in `entries`.
- For each entry in the `layout` [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout), the corresponding entry object in `entries` binds the correct resource type. For example, a `buffer` resource layout object has a `GPUBufferBinding` object specified in the corresponding binding.
- If the resource layout object is a `buffer`:
  - The corresponding bound [GPUBuffer](Web-API-GPUBuffer--a36108a734.md):
    - Has its bound part (as specified by `offset` and `size`) contained inside it completely, with a non-zero size.
    - Has a size bigger than the `buffer` resource layout's `minBindingSize`.
  - If the resource layout object `type` is `"uniform"`:
    - The bound [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) has a `usage` that includes `GPUBufferUsage.UNIFORM`.
    - The effective size of the bound buffer segment is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxUniformBufferBindingSize` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
    - The specified `GPUBufferBinding` `offset` is a multiple of the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `minUniformBufferOffsetAlignment` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
  - If the resource layout object `type` is `"storage"` or `"read-only-storage"`:
    - The bound [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) has a `usage` that includes `GPUBufferUsage.STORAGE`.
    - The effective size of the bound buffer segment is less than or equal to the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxStorageBufferBindingSize` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
    - The effective size of the bound buffer segment is a multiple of 4.
    - The specified `GPUBufferBinding` `offset` is a multiple of the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `minStorageBufferOffsetAlignment` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- If the resource layout object is a `storageTexture`, the corresponding bound [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView):
  - Has a `dimension` equal to the resource layout object's `viewDimension` (see [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) for more details of a texture view's settings).
  - Has a `format` equal to the resource layout object's `sampleType`.
  - Has a `mipLevelCount` equal to 1.
  - Is a view of a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) with a `usage` that includes `GPUTextureUsage.STORAGE_BINDING`.
- If the resource layout object is a `texture`, the corresponding bound [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView):
  - Has a `dimension` equal to the resource layout object's `viewDimension` (see [GPUTexture.createView()](Web-API-GPUTexture-createView--b9de29d915.md) for more details of a texture view's settings).
  - Has a `format` compatible with the resource layout object's `sampleType`.
  - Is a view of a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) with a `usage` that includes `GPUTextureUsage.TEXTURE_BINDING`.
  - is a view of a [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) with a `sampleCount` greater than 1 if the resource layout object's `multisampled` property is `true`, or equal to 1 if it is `false`.

## Examples

> [!NOTE]
> The [WebGPU samples](https://webgpu.github.io/webgpu-samples/) feature many more examples.

### Basic example

Our [basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/) shows an example of creating a bind group layout and then using that as a template when creating a bind group.

```js
// …

const bindGroupLayout = device.createBindGroupLayout({
  entries: [
    {
      binding: 0,
      visibility: GPUShaderStage.COMPUTE,
      buffer: {
        type: "storage",
      },
    },
  ],
});

const bindGroup = device.createBindGroup({
  layout: bindGroupLayout,
  entries: [
    {
      binding: 0,
      resource: {
        buffer: output,
      },
    },
  ],
});

// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroup)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
