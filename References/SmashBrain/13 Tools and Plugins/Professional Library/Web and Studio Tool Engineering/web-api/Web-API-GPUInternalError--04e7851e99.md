---
title: MDN — GPUInternalError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUInternalError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49b44fc4fd908aa10f3ed0e4206a0f8bb338e31a2ca60bd6f3f65c3741d8314b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — GPUInternalError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUSupportedLimits](Web-API-GPUSupportedLimits--b77b40d7de.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUInternalError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuinternalerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuinternalerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUInternalError`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUInternalError`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) describes an application error indicating that an operation failed for a system or implementation-specific reason, even when all validation requirements were satisfied.

It represents one of the types of errors surfaced by [GPUDevice.popErrorScope](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/popErrorScope) and the [uncapturederror](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/uncapturederror_event) event.

Internal errors occur when something happens in the WebGPU implementation that wasn't caught by validation and wasn't clearly identifiable as an out-of-memory error. It generally means that an operation your code performed hit a system limit in a way that was difficult to express with WebGPU's [supported limits](Web-API-GPUSupportedLimits--b77b40d7de.md). The same operation might succeed on a different device. These can only be raised by pipeline creation, usually if the shader is too complex for the device.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUInternalError)

## Constructor

- [GPUInternalError()](https://developer.mozilla.org/en-US/docs/Web/API/GPUInternalError/GPUInternalError)
  - : Creates a new `GPUInternalError` object instance.

## Instance properties

The `message` property is inherited from its parent, [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError):

- [message](https://developer.mozilla.org/en-US/docs/Web/API/GPUError/message) *[experimental]* *[read-only]*
  - : A string providing a human-readable message that explains why the error occurred.

## Examples

The following example uses an error scope to capture a suspected validation error, logging it to the console.

```js
device.pushErrorScope("internal");

let module = device.createShaderModule({
  code: shader, // REALLY complex shader
});

device.popErrorScope().then((error) => {
  if (error) {
    // error is a GPUInternalError object instance
    module = null;
    console.error(`An error occurred while creating shader: ${error.message}`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUInternalError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUInternalError)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
- [WebGPU Error Handling best practices](https://toji.dev/webgpu-best-practices/error-handling)
