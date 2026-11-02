---
title: 'MDN — GPUDevice: limits property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/limits
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bde894d10278c7e2b663ebf1289d0378abaf3184f66615e4c57387c3e2da010b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — GPUDevice: limits property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUAdapter: limits property](Web-API-GPUAdapter-limits--42cc9c6976.md) · [GPUAdapter: requestDevice() method](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/limits) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/limits/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/limits/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GPUDevice.limits`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`limits`** read-only property of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface returns a [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) object that describes the limits supported by the device. All limit values will be included, and the limits requested during the creation of the device (i.e., when [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) is called) will be reflected in those values.

> [!NOTE]
> Not all limits will be reported as expected, even if they are supported by the underlying hardware. See [GPUAdapter.limits](Web-API-GPUAdapter-limits--42cc9c6976.md) for more details.

## Value

A [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) object instance.

## Examples

In the following code we query the `GPUAdapter.limits` value of `maxBindGroups` to see if it is equal to or greater than 6. Our theoretical example app ideally needs 6 bind groups, so if the returned value is >= 6, we add a maximum limit of 6 to the `requiredLimits` object.

We then check that the expected limit has been set on the resulting device by logging its value to the console.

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

  console.log(device.limits.maxBindGroups);

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/limits)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/limits)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
