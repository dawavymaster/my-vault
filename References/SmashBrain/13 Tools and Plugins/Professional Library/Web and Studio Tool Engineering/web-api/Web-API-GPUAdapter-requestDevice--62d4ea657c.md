---
title: 'MDN — GPUAdapter: requestDevice() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/requestDevice
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 409d661f41bd5c1ad89cef1ee68a470d2e98933fa7620bac4dcbe9ace52a74d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 494
---

# MDN — GPUAdapter: requestDevice() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [GPUAdapter: features property](Web-API-GPUAdapter-features--cbef05d35a.md) · [GPUAdapter: limits property](Web-API-GPUAdapter-limits--42cc9c6976.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/requestDevice) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuadapter/requestdevice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuadapter/requestdevice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUAdapter.requestDevice`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`requestDevice()`** method of the
[GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) object, which is the primary interface for communicating with the GPU.

## Syntax

```js-nolint
requestDevice()
requestDevice(descriptor)
```

### Parameters

- `descriptor` *[optional]*
  - : An object containing the following properties:
    - `defaultQueue` *[optional]*
      - : An object that provides information for the device's default [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) (as returned by [GPUDevice.queue](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/queue)). This object has a single property — `label` — which provides the default queue with a [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/label) value. If no value is provided, this defaults to an empty object, and the default queue's label will be an empty string.
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the [GPUDevice](Web-API-GPUDevice--6523c7f14a.md), for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `requiredFeatures` *[optional]*
      - : An array of strings representing additional functionality that you want supported by the returned [GPUDevice](Web-API-GPUDevice--6523c7f14a.md). The `requestDevice()` call will fail if the `GPUAdapter` cannot provide these features. See [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) for a full list of possible features. This defaults to an empty array if no value is provided.
    - `requiredLimits` *[optional]*
      - : An object containing properties representing the limits that you want supported by the returned [GPUDevice](Web-API-GPUDevice--6523c7f14a.md). The `requestDevice()` call will fail if the `GPUAdapter` cannot provide these limits. Each key with a non-`undefined` value must be the name of a member of [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md).
        > [!NOTE]
        > You can request unknown limits when requesting a GPU device without causing an error. Such limits will be `undefined`. This is useful because it makes WebGPU code less brittle — a codebase won't stop working because a limit no longer exists in the adapter.

Not all features and limits will be available to WebGPU in all browsers that support it, even if they are supported by the underlying hardware. See the [features](Web-API-GPUAdapter-features--cbef05d35a.md) and [limits](Web-API-GPUAdapter-limits--42cc9c6976.md) pages for more information.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills with a [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) object instance.

If you make a duplicate call, i.e., call `requestDevice()` on a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) that `requestDevice()` was already called on, the promise rejects with an `OperationError` because the associated `GPUAdapter` is consumed when a `GPUDevice` is created.

### Exceptions

- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The promise rejects with an `OperationError` if either:
    - The limits included in the `requiredLimits` property are not supported by the [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter), either because they are not valid limits, or because their values are higher than the adapter's values for those limits.
    - The `GPUAdapter` has been consumed by having `requestDevice()` called on it previously.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The promise rejects with a `TypeError` if the features included in the `requiredFeatures` property are not supported by the [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter).

## Examples

### Basic example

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

### Requesting specific features and limits

In the following code we:

1. Check whether a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) has the `texture-compression-astc` feature available. If so, we push it into the array of `requiredFeatures`.
2. Query the `GPUAdapter.limits` value of `maxBindGroups` to see if it is equal to or greater than 6. Our theoretical example app ideally needs 6 bind groups, so if the returned value is >= 6, we add a maximum limit of 6 to the `requiredLimits` object.
3. Request a device with those feature and limit requirements, plus a `defaultQueue` label.

```js
async function init() {
  if (!navigator.gpu) {
    throw Error("WebGPU not supported.");
  }

  const adapter = await navigator.gpu.requestAdapter();
  if (!adapter) {
    throw Error("Couldn't request WebGPU adapter.");
  }

  const requiredFeatures = [];

  if (adapter.features.has("texture-compression-astc")) {
    requiredFeatures.push("texture-compression-astc");
  }

  const requiredLimits = {};

  // App ideally needs 6 bind groups, so we'll try to request what the app needs
  if (adapter.limits.maxBindGroups >= 6) {
    requiredLimits.maxBindGroups = 6;
  }

  const device = await adapter.requestDevice({
    defaultQueue: {
      label: "my_queue",
    },
    requiredFeatures,
    requiredLimits,
  });

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/requestDevice)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/requestDevice)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
