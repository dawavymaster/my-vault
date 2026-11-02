---
title: 'MDN — GPUDevice: features property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/features
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 67c72bcd4e9d4416d55d60fbaa85d0892e0109a208e7b2bb3f19c04bec41eb46
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — GPUDevice: features property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUAdapter: features property](Web-API-GPUAdapter-features--cbef05d35a.md) · [GPUAdapter: requestDevice() method](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/features) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/features/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/features/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GPUDevice.features`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`features`** read-only property of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface returns a [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) object that describes additional functionality supported by the device. Only features requested during the creation of the device (i.e., when [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) is called) are included.

> [!NOTE]
> Not all features will be available to WebGPU in all browsers that support it, even if the features are supported by the underlying hardware. See [GPUAdapter.features](Web-API-GPUAdapter-features--cbef05d35a.md) for more details.

## Value

A [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) object instance. This is a [setlike](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) object.

## Examples

In the following code we check whether a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) has the `texture-compression-astc` feature available. If so, we push it into the array of `requiredFeatures`, and request a device with that feature requirement using [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md).

We then log all items in the `GPUDevice.features` set to the console. This set should only contain a single item — `texture-compression-astc` — as that was the only feature requested when the device was created.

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

  const device = await adapter.requestDevice({
    requiredFeatures,
  });

  device.features.forEach((value) => {
    console.log(value);
  });

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/features)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/features)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
