---
title: 'MDN — GPUDevice: lost property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/lost
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b8332338ed1c73eafb683e7540977f6e038fa842fd1a76c6e11c812652c38629
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 242
---

# MDN — GPUDevice: lost property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUAdapter: requestDevice() method](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/lost) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/lost/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/lost/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GPUDevice.lost`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`lost`** read-only property of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface contains a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that remains pending throughout the device's lifetime and resolves with a [GPUDeviceLostInfo](https://developer.mozilla.org/en-US/docs/Web/API/GPUDeviceLostInfo) object when the device is lost.

[GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) will never return `null`, and it will reject only if the request is invalid, i.e., it exceeds the capabilities of the [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter). If a valid device request can't be fulfilled for some reason however it may resolve to a device that has already been lost. Additionally, devices can be lost at any time after creation for a variety of reasons (such as browser resource management or driver updates), so it's a good idea to always handle lost devices gracefully.

Many causes for lost devices are transient, so you should try getting a new device once a previous one has been lost unless the loss was caused by the application intentionally destroying the device (i.e., with [GPUDevice.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/destroy)). Note that any WebGPU resources created with a previous device (buffers, textures, etc.) will need to be re-created with the new one.

> [!NOTE]
> Also bear in mind that a `GPUAdapter` may become unavailable, e.g., if the physical GPU is unplugged from the system or disabled to save power. From then on, the adapter can no longer return valid devices, and will always return already-lost devices.

## Value

A promise that resolves with a [GPUDeviceLostInfo](https://developer.mozilla.org/en-US/docs/Web/API/GPUDeviceLostInfo) object when the device is lost.

## Examples

```js
async function init() {
  if (!navigator.gpu) {
    throw Error("WebGPU not supported.");
  }

  const adapter = await navigator.gpu.requestAdapter();
  if (!adapter) {
    throw Error("Couldn't request WebGPU adapter.");
  }

  // Create a GPUDevice
  let device = await adapter.requestDevice(descriptor);

  // Use lost to handle lost devices
  device.lost.then((info) => {
    console.error(`WebGPU device was lost: ${info.message}`);
    device = null;

    if (info.reason !== "destroyed") {
      init();
    }
  });

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/lost)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/lost)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
