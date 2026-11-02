---
title: MDN — GPUSupportedLimits
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUSupportedLimits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3841d8ff106f77ce9730a29a5d614bd77ab2e4f7362f18291d882b1a599050b2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
---

# MDN — GPUSupportedLimits

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUAdapter: limits property](Web-API-GPUAdapter-limits--42cc9c6976.md) · [GPUAdapter: requestDevice() method](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUSupportedLimits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpusupportedlimits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpusupportedlimits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUSupportedLimits`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUSupportedLimits`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) describes the limits supported by a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUSupportedLimits)

## Instance properties

The following limits are represented by properties in a `GPUSupportedLimits` object. See the [Limits](https://gpuweb.github.io/gpuweb/#limits) section of the specification for detailed descriptions of what the limits relate to.

All properties are read-only.

| Limit name                                                                                                                                                                                                                                                            | Default value            |
| --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ |
| `maxTextureDimension1D`                                                                                                                                                                                                                                               | 8192                     |
| `maxTextureDimension2D`                                                                                                                                                                                                                                               | 8192                     |
| `maxTextureDimension3D`                                                                                                                                                                                                                                               | 2048                     |
| `maxTextureArrayLayers`                                                                                                                                                                                                                                               | 256                      |
| `maxBindGroups`                                                                                                                                                                                                                                                       | 4                        |
| `maxBindingsPerBindGroup`                                                                                                                                                                                                                                             | 640                      |
| `maxDynamicUniformBuffersPerPipelineLayout`                                                                                                                                                                                                                           | 8                        |
| `maxDynamicStorageBuffersPerPipelineLayout`                                                                                                                                                                                                                           | 4                        |
| `maxSampledTexturesPerShaderStage`                                                                                                                                                                                                                                    | 16                       |
| `maxSamplersPerShaderStage`                                                                                                                                                                                                                                           | 16                       |
| `maxStorageBuffersInFragmentStage`                                                                                                                                                                                                                                    | 8                        |
| `maxStorageBuffersInVertexStage`                                                                                                                                                                                                                                      | 8                        |
| `maxStorageBuffersPerShaderStage`                                                                                                                                                                                                                                     | 8                        |
| `maxStorageTexturesInFragmentStage`                                                                                                                                                                                                                                   | 4                        |
| `maxStorageTexturesInVertexStage`                                                                                                                                                                                                                                     | 4                        |
| `maxStorageTexturesPerShaderStage`                                                                                                                                                                                                                                    | 4                        |
| `maxUniformBuffersPerShaderStage`                                                                                                                                                                                                                                     | 12                       |
| `maxUniformBufferBindingSize`                                                                                                                                                                                                                                         | 65536 bytes              |
| `maxStorageBufferBindingSize`                                                                                                                                                                                                                                         | 134217728 bytes (128 MB) |
| `minUniformBufferOffsetAlignment`                                                                                                                                                                                                                                     | 256 bytes                |
| `minStorageBufferOffsetAlignment`                                                                                                                                                                                                                                     | 256 bytes                |
| `maxVertexBuffers`                                                                                                                                                                                                                                                    | 8                        |
| `maxBufferSize`                                                                                                                                                                                                                                                       | 268435456 bytes (256 MB) |
| `maxVertexAttributes`                                                                                                                                                                                                                                                 | 16                       |
| `maxVertexBufferArrayStride`                                                                                                                                                                                                                                          | 2048 bytes               |
| `maxInterStageShaderComponents` *[deprecated]* [Upstream template: non-standard_inline] (use `maxInterStageShaderVariables` instead, see [deprecation notice](https://developer.chrome.com/blog/new-in-webgpu-133#deprecate_maxinterstageshadercomponents_limit) for more info) | 60                       |
| `maxInterStageShaderVariables`                                                                                                                                                                                                                                        | 16                       |
| `maxColorAttachments`                                                                                                                                                                                                                                                 | 8                        |
| `maxColorAttachmentBytesPerSample`                                                                                                                                                                                                                                    | 32                       |
| `maxComputeWorkgroupStorageSize`                                                                                                                                                                                                                                      | 16384 bytes              |
| `maxComputeInvocationsPerWorkgroup`                                                                                                                                                                                                                                   | 256                      |
| `maxComputeWorkgroupSizeX`                                                                                                                                                                                                                                            | 256                      |
| `maxComputeWorkgroupSizeY`                                                                                                                                                                                                                                            | 256                      |
| `maxComputeWorkgroupSizeZ`                                                                                                                                                                                                                                            | 64                       |
| `maxComputeWorkgroupsPerDimension`                                                                                                                                                                                                                                    | 65535                    |

## Description

The `GPUSupportedLimits` object for the current adapter is accessed via the [GPUAdapter.limits](Web-API-GPUAdapter-limits--42cc9c6976.md) property.

Instead of reporting the exact limits of each GPU, browsers typically report different tier values of different limits (to reduce the unique information available to drive-by fingerprinting).
For example, the tiers of a certain limit might be 2048, 8192, and 32768.
If your GPU's actual limit is 16384, the browser will still report 8192.

Given that different browsers will handle this differently and the tier values may change over time, it is hard to provide an accurate account of what limit values to expect — thorough testing is advised.

Note that when calling [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) to request a [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) that meets some minimum requirements ("limits"), you pass an object that has the same property names as `GPUSupportedLimits`.

## Examples

In the following code we query the `GPUAdapter.limits` value of `maxBindGroups` to see if it is equal to or greater than 6.
Our theoretical example app ideally needs 6 bind groups, so if the returned value is >= 6, we add a maximum limit of 6 to the `requiredLimits` object.
We then request a device with that limit requirement using [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md):

```js
async function init() {
  if (!navigator.gpu) {
    throw Error("WebGPU not supported.");
  }

  const adapter = await navigator.gpu.requestAdapter();
  if (!adapter) {
    throw Error("Couldn't request WebGPU adapter.");
  }

  const requiredLimits = {};

  // App ideally needs 6 bind groups, so we'll try to request what the app needs
  if (adapter.limits.maxBindGroups >= 6) {
    requiredLimits.maxBindGroups = 6;
  }

  const device = await adapter.requestDevice({
    requiredLimits,
  });

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUSupportedLimits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUSupportedLimits)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
