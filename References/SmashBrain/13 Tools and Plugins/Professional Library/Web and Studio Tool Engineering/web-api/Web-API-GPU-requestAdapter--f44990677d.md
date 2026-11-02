---
title: 'MDN — GPU: requestAdapter() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 186a6f91127e6b8867390979a27d364f353b7f2a52a2f5d62920c0d2d0ce218c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 708
---

# MDN — GPU: requestAdapter() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpu/requestadapter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpu/requestadapter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPU.requestAdapter`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`requestAdapter()`** method of the [GPU](https://developer.mozilla.org/en-US/docs/Web/API/GPU) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) object instance. From this you can request a [GPUDevice](Web-API-GPUDevice--6523c7f14a.md), adapter info, features, and limits.

Note that the user agent chooses whether to return an adapter. If so, it chooses according to the provided options. If no options are provided, the device will provide access to the default adapter, which is usually good enough for most purposes.

## Syntax

```js-nolint
requestAdapter()
requestAdapter(options)
```

### Parameters

- `options` *[optional]*
  - : An object that can contain the following properties:
    - `featureLevel` *[optional]*
      - : An enumerated value that specifies the set of features the returned adapter will support. Available values are:
        - `core`
          - : The default value. Specifies that the `GPUAdapter` supports all core WebGPU features and limits, which allows applications to support devices with modern platform graphics APIs. This is referred to as "core" WebGPU. Adapters that support core WebGPU will have the `core-features-and-limits` feature available (see [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)).
        - `compatibility`
          - : Specifies that the `GPUAdapter` supports a restricted subset of the WebGPU API capable of running in older graphics APIs such as OpenGL ES 3.1 and Direct3D 11. This setting opts WebGPU into [compatibility mode](Web-API-WebGPU_API--c9eb713b36.md).
    - `powerPreference` *[optional]*
      - : An enumerated value that can be used to provide a hint to the user agent indicating what class of adapter should be chosen from the system's available adapters. Available values are:
        - `undefined` (or not specified)
          - : Provides no hint.
        - `"low-power"`
          - : Provides a hint to prioritize power savings over performance. If your app runs OK with this setting, it is recommended to use it, as it can significantly improve battery life on portable devices. This is usually the default if no options are provided.
        - `"high-performance"`
          - : Provides a hint to prioritize performance over power consumption. You are encouraged to only specify this value if absolutely necessary, since it may significantly decrease battery life on portable devices. It may also result in increased [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) loss — the system will sometimes elect to switch to a lower-power adapter to save power.

        This hint's primary purpose is to influence which GPU is used in a multi-GPU system. For instance, some laptops have a low-power integrated GPU and a high-performance discrete GPU. Different factors may affect which adapter is returned including battery status, attached displays, or removable GPUs.

        > [!NOTE]
        > On Chrome running on dual-GPU macOS devices, if `requestAdapter()` is called without a `powerPreference` option, the high-performance discrete GPU is returned when the user's device is on AC power. Otherwise, the low-power integrated GPU is returned.

### Fallback adapters

The adapter provided by the user agent may be a **fallback adapter**, if it determines it to be the most appropriate option available. A fallback adapter generally has significant performance caveats in exchange for some combination of wider compatibility, more predictable behavior, or improved privacy. For example, some browsers may offer a software-based implementation of the API via a fallback adapter. A fallback adapter will not be available on every system.

If you wish to prevent your apps from running on fallback adapters, you should check the [GPUAdapter.isFallbackAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/isFallbackAdapter) attribute prior to requesting a [GPUDevice](Web-API-GPUDevice--6523c7f14a.md).

> [!NOTE]
> The specification includes a `forceFallbackAdapter` option for `requestAdapter()`. This is a boolean that, if set to `true`, forces the user agent to return a fallback adapter if one is available. This is not yet supported by any browser.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) object instance if the request is successful.

`requestAdapter()` will resolve to `null` if an appropriate adapter is not available.

### Exceptions

None.

## Examples

### Basic usage

```js
async function init() {
  if (!navigator.gpu) {
    throw Error("WebGPU not supported.");
  }

  const adapter = await navigator.gpu.requestAdapter();
  if (!adapter) {
    throw Error("Couldn't request WebGPU adapter.");
  }

  const device = await adapter.requestDevice();

  // …
}
```

### Using compatibility mode only if necessary

You can create an application that will use compatibility mode only if necessary, and upgrade to core WebGPU if the core feature set is available.

To do so, first request a compatibility mode adapter:

```js
const adapter = await navigator.gpu.requestAdapter({
  featureLevel: "compatibility",
});
```

Next, check whether the `core-features-and-limits` feature is available when using the [has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/has) method available on the [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) object. If it is, request a [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) with `core-features-and-limits` as a required feature. If not, don't specify that required feature.

```js
const hasCore = adapter.features.has("core-features-and-limits");
const device = await adapter.requestDevice({
  requiredFeatures: [...(hasCore ? ["core-features-and-limits"] : [])],
});
```

Subsequent code that wants to check if the device is a core or compatibility device should check the device's features:

```js
const isCore = device.features.has("core-features-and-limits");
```

The `isCore` value will always be `true` on a core device.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPU/requestAdapter)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
