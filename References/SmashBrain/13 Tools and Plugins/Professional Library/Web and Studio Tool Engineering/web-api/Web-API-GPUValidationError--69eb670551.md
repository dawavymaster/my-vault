---
title: MDN — GPUValidationError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUValidationError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3b6f73d2cfc8b30c63718c9e72f74898b3823060734da388fd12dd3c575fc654
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — GPUValidationError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUDevice: createBindGroup() method](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUValidationError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuvalidationerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuvalidationerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUValidationError`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUValidationError`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) describes an application error indicating that an operation did not pass the WebGPU API's validation constraints.

It represents one of the types of errors surfaced by [GPUDevice.popErrorScope](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/popErrorScope) and the [uncapturederror](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/uncapturederror_event) event.

Validation errors occur whenever invalid inputs are given to a WebGPU call. These are consistent, predictable, and should not occur provided your app is well-formed. They will occur in the same way on every device your code runs on, so once you've fixed any errors that show up during development you probably don't need to observe them directly most of the time. An exception to that rule is if you're consuming user-supplied assets, shaders, etc., in which case watching for validation errors while loading could be helpful.

> [!NOTE]
> We have attempted to provide useful information to help you understand why validation errors are occurring in your WebGPU code in "Validation" sections where appropriate, which list criteria to meet to avoid validation errors. See for example the [`GPUDevice.createBindGroup()` Validation section](Web-API-GPUDevice-createBindGroup--5e1652fd4c.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUValidationError)

## Constructor

- [GPUValidationError()](https://developer.mozilla.org/en-US/docs/Web/API/GPUValidationError/GPUValidationError)
  - : Creates a new `GPUValidationError` object instance.

## Instance properties

The `message` property is inherited from its parent, [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError):

- [message](https://developer.mozilla.org/en-US/docs/Web/API/GPUError/message) *[experimental]* *[read-only]*
  - : A string providing a human-readable message that explains why the error occurred.

## Examples

The following example uses an error scope to capture a suspected validation error, logging it to the console.

```js
device.pushErrorScope("validation");

let sampler = device.createSampler({
  maxAnisotropy: 0, // Invalid, maxAnisotropy must be at least 1.
});

device.popErrorScope().then((error) => {
  if (error) {
    // error is a GPUValidationError object instance
    sampler = null;
    console.error(`An error occurred while creating sampler: ${error.message}`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUValidationError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUValidationError)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
- [WebGPU Error Handling best practices](https://toji.dev/webgpu-best-practices/error-handling)
