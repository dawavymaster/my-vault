---
title: 'MDN — GPUDevice: createBindGroupLayout() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroupLayout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4ed49b9f308a2b7759797ddf0b23db493e5997dca72487de55649d57b4b0cf42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1216
---

# MDN — GPUDevice: createBindGroupLayout() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Bitwise flags](../glossary/Glossary-Bitwise_flags--401147445f.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createBindGroup() method](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) · [GPUDevice: createBuffer() method](Web-API-GPUDevice-createBuffer--014d069a8f.md) · [GPUDevice: createSampler() method](Web-API-GPUDevice-createSampler--9f7667dced.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroupLayout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createbindgrouplayout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createbindgrouplayout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createBindGroupLayout`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createBindGroupLayout()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) that defines the structure and purpose of related GPU resources such as buffers that will be used in a pipeline, and is used as a template when creating [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup)s.

## Syntax

```js-nolint
createBindGroupLayout(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `entries`
      - : An array of [entry objects](#entry_objects), each one of which describes a single shader resource binding to be included in the [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout). Each entry will correspond to an entry defined in a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) (created via a [GPUDevice.createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) call) that uses this [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) object as a template.
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

### Entry objects

An entry object includes the following properties:

- `binding`
  - : A number representing a unique identifier for this particular entry, which matches the `binding` value of a corresponding [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry. In addition, it matches the `n` index value of the corresponding [`@binding(n)`](https://gpuweb.github.io/gpuweb/wgsl/#attribute-binding) attribute in the shader ([GPUShaderModule](https://developer.mozilla.org/en-US/docs/Web/API/GPUShaderModule)) used in the related pipeline.
- `visibility`
  - : One or more [bitwise flags](../glossary/Glossary-Bitwise_flags--401147445f.md) defining the shader stages that a [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry corresponding to this entry will be visible to. Possible values are:
    - `GPUShaderStage.COMPUTE`: The bind group entry will be accessible to compute shaders.
    - `GPUShaderStage.FRAGMENT`: The bind group entry will be accessible to fragment shaders.
    - `GPUShaderStage.VERTEX`: The bind group entry will be accessible to vertex shaders.

    Note that multiple stages can be specified by separating values with [bitwise OR](../web-javascript/Web-JavaScript-Reference-Operators-Bitwise_OR--712870fc22.md), for example: `GPUShaderStage.FRAGMENT | GPUShaderStage.VERTEX`.

- "Resource layout object"
  - : An object that defines the required binding resource type and structure of the [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry corresponding to this entry. This property can be one of `buffer`, `externalTexture`, `sampler`, `storageTexture`, or `texture`, the object structures of which are described in the next section.

### Resource layout objects

The resource layout object can be one of the following (see also [GPUDevice.createBindGroup()](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) for details of how the required resources for each entry are structured):

- `buffer`: Indicates that the corresponding [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry will be a `GPUBufferBinding` object, which contains a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) plus `offset` and `size` values. A `buffer` resource layout object can contain the following properties:
  - `hasDynamicOffset` *[optional]*
    - : A boolean. If set to `true`, it indicates that this binding requires a dynamic offset, for example as set during a [GPURenderPassEncoder.setBindGroup()](Web-API-GPURenderPassEncoder-setBindGroup--dd3663991c.md) call. If omitted, `hasDynamicOffset` defaults to `false`.

  - `minBindingSize` *[optional]*
    - : A number indicating the minimum allowed size, in bytes, of bound buffers. If omitted, `minBindingSize` defaults to 0. If the value is 0, minimum buffer size is ignored during pipeline creation and is instead validated by issued draw/dispatch commands.

  - `type` *[optional]*
    - : An enumerated value specifying the required type for [GPUBuffer](Web-API-GPUBuffer--a36108a734.md)s bound to this binding (see [GPUDevice.createBuffer()](Web-API-GPUDevice-createBuffer--014d069a8f.md) for more information on buffer types). Possible values are:
      - `"read-only-storage"`: A read-only buffer created with a `usage` of `GPUBufferUsage.STORAGE`.
      - `"storage"`: A writable buffer created with a `usage` of `GPUBufferUsage.STORAGE`.
      - `"uniform"`: A buffer created with a `usage` of `GPUBufferUsage.UNIFORM`.

      If omitted, `type` defaults to `"uniform"`.

- `externalTexture`: Indicates that the corresponding [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry will be a [GPUExternalTexture](https://developer.mozilla.org/en-US/docs/Web/API/GPUExternalTexture) object. An `externalTexture` resource layout object is empty — `{}`.

- `sampler`: Indicates that the corresponding [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry will be a [GPUSampler](https://developer.mozilla.org/en-US/docs/Web/API/GPUSampler) object. A `sampler` resource layout object can contain the following properties:
  - `type` *[optional]*
    - : An enumerated value specifying the required type for [GPUSampler](https://developer.mozilla.org/en-US/docs/Web/API/GPUSampler)s bound to this binding (see [GPUDevice.createSampler()](Web-API-GPUDevice-createSampler--9f7667dced.md) for more information on sampler types). Possible values are:
      - `"comparison"`: A comparison sampler.
      - `"filtering"`: A filtering sampler.
      - `"non-filtering"`: A non-filtering sampler.

      If omitted, `type` defaults to `"filtering"`.

- `storageTexture`: Indicates that the corresponding [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry will be a [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView) object. A `storageTexture` resource layout object can contain the following properties:
  - `access` *[optional]*
    - : An enumerated value specifying whether texture views bound to this binding will be bound for read and/or write access. Possible values are:
      - `"read-only"`: Enables WGSL code to read storage textures.
      - `"read-write"`: Enables WGSL code to read and write to storage textures.
      - `"write-only"`: The default value; enables WGSL code to write to storage textures.

      The `"read-only"` and `"read-write"` values can only be used if the [`"readonly_and_readwrite_storage_textures"`](Web-API-WGSLLanguageFeatures--cc0e8e0ed7.md) WGSL language extension is present in [WGSLLanguageFeatures](Web-API-WGSLLanguageFeatures--cc0e8e0ed7.md). If this is not the case, a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated.

  - `format`
    - : An enumerated value specifying the required format of texture views bound to this binding. See the specification's [Texture Formats](https://gpuweb.github.io/gpuweb/#enumdef-gputextureformat) section for all the available `format` values. Also see [Tier 1 and Tier 2 texture formats](Web-API-GPUDevice-createTexture--3b462893a9.md).
      > [!NOTE]
      > Use of the `bgra8unorm` format for read-only storage textures is deprecated. The specification explicitly disallows this, as this format is intended for write-only access and is not portable. Any browser support for this combination is considered a bug.
  - `viewDimension` *[optional]*
    - : An enumerated value specifying the required dimension for texture views bound to this binding. Possible values are:
      - `"1d"`: The texture is viewed as a one-dimensional image.
      - `"2d"`: The texture is viewed as a single two-dimensional image.
      - `"2d-array"`: The texture is viewed as an array of two-dimensional images.
      - `"cube"`: The texture is viewed as a cubemap. The view has 6 array layers, corresponding to the `[+X, -X, +Y, -Y, +Z, -Z]` faces of the cube. Sampling is done seamlessly across the faces of the cubemap.
      - `"cube-array"`: The texture is viewed as a packed array of `n` cubemaps, each with 6 array layers corresponding to the `[+X, -X, +Y, -Y, +Z, -Z]` faces of the cube. Sampling is done seamlessly across the faces of the cubemaps.
      - `"3d"`: The texture is viewed as a three-dimensional image.

      If omitted, `viewDimension` defaults to `"2d"`.

- `texture`: Indicates that the corresponding [GPUBindGroup](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroup) entry will be a [GPUTextureView](https://developer.mozilla.org/en-US/docs/Web/API/GPUTextureView) object. A `texture` resource layout object can contain the following properties:
  - `multisampled` *[optional]*
    - : A boolean. A value of `true` indicates that texture views bound to this binding must be multi-sampled. If omitted, `multisampled` defaults to `false`.

  - `sampleType` *[optional]*
    - : An enumerated value specifying the sample type required for texture views bound to this binding (see [GPUDevice.createTexture()](Web-API-GPUDevice-createTexture--3b462893a9.md) for more information on texture view types). Possible values are:
      - `"depth"`
      - `"float"`
      - `"sint"`
      - `"uint"`
      - `"unfilterable-float"`

      If omitted, `sampleType` defaults to `"float"`.

  - `viewDimension` *[optional]*
    - : An enumerated value specifying the required dimension for texture views bound to this binding. Possible and default values are the same as for `storageTexture` resource layout objects — see above.

### Return value

A [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) object instance.

### Validation

The following criteria must be met when calling **`createBindGroupLayout()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUBindGroupLayout](https://developer.mozilla.org/en-US/docs/Web/API/GPUBindGroupLayout) object is returned:

- Each entry's `binding` value is unique.
- Each entry's `binding` value is less than the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md)'s `maxBindingsPerBindGroup` [limit](Web-API-GPUSupportedLimits--b77b40d7de.md).
- The number of entries does not exceed the [binding slot limits](https://gpuweb.github.io/gpuweb/#exceeds-the-binding-slot-limits).
- Only 1 resource layout object is defined per entry.
- If an entry's `visibility` includes `GPUShaderStage.VERTEX`:
  - If its resource layout object is a `buffer`, its `type` is not `"storage"`.
  - Its resource layout object is not a `storageTexture`.
- If an entry's resource layout object is a `texture`, and its `multisampled` value is `true`:
  - Its `viewDimension` is `"2d"`.
  - Its `sampleType` is not `"float"`.
- If an entry's resource layout object is a `storageTexture`:
  - Its `viewDimension` is not `"cube"` or `"cube-array"`.
  - Its `format` is a format that supports storage usage.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroupLayout)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBindGroupLayout)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
