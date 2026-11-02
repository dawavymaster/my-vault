---
title: 'MDN — GPUAdapter: features property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/features
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a40fd37cb7bbad2ef75d378e93c7ecba8c5764d529007067dc50245cbb86a8e3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — GPUAdapter: features property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUAdapter: requestDevice() method](Web-API-GPUAdapter-requestDevice--62d4ea657c.md) · [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [Set](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/features) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuadapter/features/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuadapter/features/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.GPUAdapter.features`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`features`** read-only property of the
[GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) interface returns a [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) object that describes additional functionality supported by the adapter.

You should note that not all features will be available to WebGPU in all browsers that support it, even if the features are supported by the underlying hardware. This could be due to constraints in the underlying system, browser, or adapter. For example:

- The underlying system might not be able to guarantee exposure of a feature in a way that is compatible with a certain browser.
- The browser vendor might not have found a secure way to implement support for that feature, or might just not have gotten round to it yet.

If you are hoping to take advantage of a specific additional feature in a WebGPU app, thorough testing is advised.

## Value

A [GPUSupportedFeatures](Web-API-GPUSupportedFeatures--317bd5c250.md) object instance. This is a [setlike](../web-javascript/Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) object.

## Examples

In the following code we check whether a [GPUAdapter](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter) has the `texture-compression-astc` feature available. If so, we push it into the array of `requiredFeatures`, and request a device with that feature requirement using [GPUAdapter.requestDevice()](Web-API-GPUAdapter-requestDevice--62d4ea657c.md)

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

  // …
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/features)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUAdapter/features)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
