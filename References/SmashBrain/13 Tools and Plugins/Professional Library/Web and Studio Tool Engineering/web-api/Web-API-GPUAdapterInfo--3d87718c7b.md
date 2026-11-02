---
title: MDN — GPUAdapterInfo
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e02b2c31ae10c9fa6ce4e3b7d30eff638cb420128181828ea7c77a2076088754
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 239
---

# MDN — GPUAdapterInfo

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPU: requestAdapter() method](Web-API-GPU-requestAdapter--f44990677d.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuadapterinfo/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuadapterinfo/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUAdapterInfo`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUAdapterInfo`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) contains identifying information about a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter).

An adapter's `GPUAdapterInfo` can be retrieved using the [GPUAdapter.info](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/info) property of the adapter itself, or the [GPUDevice.adapterInfo](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/adapterInfo) property of a device that originated from the adapter.

This object allows developers to access specific details about the user's GPU so that they can preemptively apply workarounds for GPU-specific bugs, or provide different codepaths to better suit different GPU architectures. Providing such information does present a security risk — it could be used for fingerprinting — therefore the information shared is kept at a minimum, and different browser vendors are likely to share different information types and granularities.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo)

## Instance properties

- [architecture](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo/architecture) *[read-only]*
  - : The name of the family or class of GPUs the adapter belongs to. Returns an empty string if it is not available.
- [description](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo/description) *[read-only]*
  - : A human-readable string describing the adapter. Returns an empty string if it is not available.
- [device](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo/device) *[read-only]*
  - : A vendor-specific identifier for the adapter. Returns an empty string if it is not available.
- [isFallbackAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo/isFallbackAdapter) *[read-only]*
  - : A boolean value. Returns `true` if the adapter is a [fallback adapter](Web-API-GPU-requestAdapter--f44990677d.md), and `false` if not.
- [subgroupMaxSize](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo/subgroupMaxSize) *[read-only]*
  - : The maximum supported [subgroup size](https://gpuweb.github.io/gpuweb/wgsl/#subgroup-size) for the [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter).
- [subgroupMinSize](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo/subgroupMinSize) *[read-only]*
  - : The minimum supported [subgroup size](https://gpuweb.github.io/gpuweb/wgsl/#subgroup-size) for the [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter).
- [vendor](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo/vendor) *[read-only]*
  - : The name of the adapter vendor. Returns an empty string if it is not available.

## Examples

### Access GPUAdapterInfo via GPUAdapter.info

```js
const adapter = await navigator.gpu.requestAdapter();
if (!adapter) {
  throw Error("Couldn't request WebGPU adapter.");
}

const adapterInfo = adapter.info;
console.log(adapterInfo.vendor);
console.log(adapterInfo.architecture);
```

### Access GPUAdapterInfo via GPUDevice.adapterInfo

```js
const adapter = await navigator.gpu.requestAdapter();
if (!adapter) {
  throw Error("Couldn't request WebGPU adapter.");
}

const myDevice = await adapter.requestDevice();

function optimizeForGpuDevice(device) {
  if (device.adapterInfo.vendor === "amd") {
    // Use AMD-specific optimizations
  } else if (device.adapterInfo.architecture.includes("turing")) {
    // Optimize for NVIDIA Turing architecture
  }
}

optimizeForGpuDevice(myDevice);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapterInfo)

## See also

- [GPUAdapter.info](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/info)
- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
