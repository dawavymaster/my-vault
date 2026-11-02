---
title: 'MDN — GPUDevice: createBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5736eaaad1dbcb16a80983c9714995dc60ab3f08119782f91158fa780b93ba14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 322
---

# MDN — GPUDevice: createBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: getMappedRange() method](Web-API-GPUBuffer-getMappedRange--3d6348108c.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUDevice](Web-API-GPUDevice--6523c7f14a.md) · [GPUOutOfMemoryError](Web-API-GPUOutOfMemoryError--b6abbf3c81.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createbuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpudevice/createbuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUDevice.createBuffer`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`createBuffer()`** method of the
[GPUDevice](Web-API-GPUDevice--6523c7f14a.md) interface creates a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) in which to store raw data to use in GPU operations.

## Syntax

```js-nolint
createBuffer(descriptor)
```

### Parameters

- `descriptor`
  - : An object containing the following properties:
    - `label` *[optional]*
      - : A string providing a label that can be used to identify the object, for example in [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
    - `mappedAtCreation` *[optional]*
      - : A boolean. If set to `true`, the buffer will be mapped upon creation, meaning that you can set the values inside the buffer immediately by calling [GPUBuffer.getMappedRange()](Web-API-GPUBuffer-getMappedRange--3d6348108c.md). The default value is `false`.

        Note that it is valid to set `mappedAtCreation: true` so you can set the buffer's initial data, even if the `GPUBufferUsage.MAP_READ` or `GPUBufferUsage.MAP_WRITE` usage flags are not set.

    - `size`
      - : A number representing the size of the buffer, in bytes. If `mappedAtCreation` is set to `true`, this must be a multiple of `4`.
    - `usage`
      - : The [bitwise flags](https://developer.mozilla.org/en-US/docs/Glossary/Bitwise%20flags) representing the allowed usages for the `GPUBuffer`. The possible values are in the [`GPUBuffer.usage` value table](Web-API-GPUBuffer-usage--6c1680c097.md).

        Note that multiple possible usages can be specified by separating values with [bitwise OR](../web-javascript/Web-JavaScript-Reference-Operators-Bitwise_OR--712870fc22.md), for example: `GPUBufferUsage.COPY_SRC | GPUBufferUsage.MAP_WRITE`.

### Return value

A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) object instance.

### Exceptions

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if `mappedAtCreation` is set to `true`, and the specified `size` is not a multiple of `4`.

### Validation

The following criteria must be met when calling **`createBuffer()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and an invalid [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) object is returned:

- A valid `usage` is specified.
- `GPUBufferUsage.MAP_READ` is specified, and no additional flags are specified other than `GPUBufferUsage.COPY_DST`.
- `GPUBufferUsage.MAP_WRITE` is specified, and no additional flags are specified other than `GPUBufferUsage.COPY_SRC`.

> [!NOTE]
> If the buffer allocation fails without any specific side-effects, a [GPUOutOfMemoryError](Web-API-GPUOutOfMemoryError--b6abbf3c81.md) object is generated.

## Examples

In our [basic compute demo](https://mdn.github.io/dom-examples/webgpu-compute-demo/), we create an output buffer to read GPU calculations to, and a staging buffer to be mapped for JavaScript access.

```js
const output = device.createBuffer({
  size: BUFFER_SIZE,
  usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_SRC,
});

const stagingBuffer = device.createBuffer({
  size: BUFFER_SIZE,
  usage: GPUBufferUsage.MAP_READ | GPUBufferUsage.COPY_DST,
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUDevice/createBuffer)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
