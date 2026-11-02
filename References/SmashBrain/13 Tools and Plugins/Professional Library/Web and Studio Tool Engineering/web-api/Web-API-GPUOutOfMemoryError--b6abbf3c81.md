---
title: MDN — GPUOutOfMemoryError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUOutOfMemoryError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d432a55d220d4de20cf549efd39c21a08d2f993f838fdbd864563bf4d23fe57a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — GPUOutOfMemoryError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUOutOfMemoryError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuoutofmemoryerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuoutofmemoryerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUOutOfMemoryError`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUOutOfMemoryError`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) describes an out-of-memory (oom) error indicating that there was not enough free memory to complete the requested operation.

It represents one of the types of errors surfaced by [GPUDevice.popErrorScope](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/popErrorScope) and the [uncapturederror](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/uncapturederror_event) event.

Out-of-memory errors should be relatively rare in a well-behaved app but are less predictable than [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)s. This is because they are dependent on the device your app is running on as well as other apps that are using GPU resources at the time.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUOutOfMemoryError)

## Constructor

- [GPUOutOfMemoryError()](https://developer.mozilla.org/en-US/docs/Web/API/GPUOutOfMemoryError/GPUOutOfMemoryError)
  - : Creates a new `GPUOutOfMemoryError` object instance.

## Instance properties

The `message` property is inherited from its parent, [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError):

- [message](https://developer.mozilla.org/en-US/docs/Web/API/GPUError/message) *[experimental]* *[read-only]*
  - : A string providing a human-readable message that explains why the error occurred.

## Examples

The following example uses an error scope to capture an out-of-memory error, logging it to the console.

```js
device.pushErrorScope("out-of-memory");

let buffer = device.createBuffer({
  size: 100_000_000_000, // 100GB; far too big
  usage: GPUBufferUsage.COPY_SRC | GPUBufferUsage.MAP_WRITE,
});

device.popErrorScope().then((error) => {
  if (error) {
    // error is a GPUOutOfMemoryError object instance
    buffer = null;
    console.error(`Out of memory, buffer too large. Error: ${error.message}`);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUOutOfMemoryError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUOutOfMemoryError)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
- [WebGPU Error Handling best practices](https://toji.dev/webgpu-best-practices/error-handling)
