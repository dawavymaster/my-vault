---
title: 'MDN — GPUDevice: createSampler() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createSampler
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad8f871454d096a15d0c9d47f6414fee955f57716c9e0d41a00a4be20b46be31
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 687
---

# MDN — GPUDevice: createSampler() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUDevice: createTexture() method](Web-API-GPUDevice-createTexture--3b462893a9.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createSampler) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createsampler/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createsampler/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createSampler`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createSampler()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUSampler](https://developer.mozilla.org/en-US/docs/Web/API/GPUSampler), which controls how shaders transform and filter texture resource data.

## Syntax

```js-nolint
createSampler()
createSampler(descriptor)
```

### Parameters

- `descriptor` *[optional]*
  - : An object containing the following properties:
    - `addressModeU` *[optional]*
      - : An enumerated value specifying the behavior of the sampler when the sample footprint width extends beyond the width of the texture. Possible values are:
        - `"clamp-to-edge"`: The texture coordinates are clamped between 0.0 and 1.0, inclusive.
        - `"repeat"`: The texture coordinates wrap to the other side of the texture.
        - `"mirror-repeat"`: The texture coordinates wrap to the other side of the texture, but the texture is flipped when the integer part of the coordinate is odd.

        If omitted, `addressModeU` defaults to `"clamp-to-edge"`.

    - `addressModeV` *[optional]*
      - : An enumerated value specifying the behavior of the sampler when the sample footprint height extends beyond the height of the texture. Possible and default values are the same as for `addressModeU`.
    - `addressModeW` *[optional]*
      - : An enumerated value specifying the behavior of the sampler when the sample footprint depth extends beyond the depth of the texture. Possible and default values are the same as for `addressModeU`.

    - `compare` *[optional]*
      - : If specified, the sampler will be a comparison sampler of the specified type. Possible (enumerated) values are:
        - `"never"`: Comparison tests never pass.
        - `"less"`: A provided value passes the comparison test if it is less than the sampled value.
        - `"equal"`: A provided value passes the comparison test if it is equal to the sampled value.
        - `"less-equal"`: A provided value passes the comparison test if it is less than or equal to the sampled value.
        - `"greater"`: A provided value passes the comparison test if it is greater than the sampled value.
        - `"not-equal"`: A provided value passes the comparison test if it is not equal to the sampled value.
        - `"greater-equal"`: A provided value passes the comparison test if it is greater than or equal to the sampled value.
        - `"always"`: Comparison tests always pass.

        Comparison samplers may use filtering, but the sampling results will be implementation-dependent and may differ from the normal filtering rules.

    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.

    - `lodMinClamp` *[optional]*
      - : A number specifying the minimum level of detail used internally when sampling a texture. If omitted, `lodMinClamp` defaults to 0.
    - `lodMaxClamp` *[optional]*
      - : A number specifying the maximum level of detail used internally when sampling a texture. If omitted, `lodMaxClamp` defaults to 32.

    - `maxAnisotropy` *[optional]*
      - : Specifies the maximum anisotropy value clamp used by the sampler. If omitted, `maxAnisotropy` defaults to 1.

        Most implementations support `maxAnisotropy` values in a range between 1 and 16, inclusive. The value used will be clamped to the maximum value that the underlying platform supports.

    - `magFilter` *[optional]*
      - : An enumerated value specifying the sampling behavior when the sample footprint is smaller than or equal to one texel. Possible values are:
        - `"nearest"`: Return the value of the texel nearest to the texture coordinates.
        - `"linear"`: Select two texels in each dimension and return a linear interpolation between their values.

        If omitted, `magFilter` defaults to `"nearest"`.

        > [!NOTE]
        > The `float32-filterable` [feature](Web-API-GPUSupportedFeatures--317bd5c250.md) needs to be enabled for `r32float`-, `rg32float`-, and `rgba32float`-[`format`](Web-API-GPUDevice-createTexture--3b462893a9.md) [GPUTexture](Web-API-GPUTexture--c8ca4c5daf.md)s to be filterable.

    - `minFilter` *[optional]*
      - : An enumerated value specifying the sampling behavior when the sample footprint is larger than one texel. Possible and default values are the same as for `magFilter`.
    - `mipmapFilter` *[optional]*
      - : An enumerated value specifying the behavior when sampling between mipmap levels. Possible and default values are the same as for `magFilter`.

### Return value

A [GPUSampler](https://developer.mozilla.org/en-US/docs/Web/API/GPUSampler) object instance.

### Validation

The following criteria must be met when calling **`createSampler()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUSampler](https://developer.mozilla.org/en-US/docs/Web/API/GPUSampler) object is returned:

- `lodMinClamp` is equal to or more than 0.
- `lodMaxClamp` is equal to or more than `lodMinClamp`.
- `maxAnisotropy` is equal to or more than 1.
- If `maxAnisotropy` is more than 1, `magFilter`, `minFilter`, and `mipmapFilter` are `"linear"`.

## Examples

The following snippet creates a `GPUSampler` that does trilinear filtering and repeats texture coordinates:

```js
// …

const sampler = device.createSampler({
  addressModeU: "repeat",
  addressModeV: "repeat",
  magFilter: "linear",
  minFilter: "linear",
  mipmapFilter: "linear",
});
```

The WebGPU samples [Shadow Mapping sample](https://webgpu.github.io/webgpu-samples/samples/shadowMapping/) uses comparison samplers to sample from a depth texture to render shadows.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createSampler)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createSampler)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
