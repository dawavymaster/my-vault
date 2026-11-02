---
title: 'MDN — GPUBuffer: mapAsync() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapAsync
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24c5add87b643387d35f3ecf0771ab52751538e6121b73ee12cbdbf670d2ec12
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 407
---

# MDN — GPUBuffer: mapAsync() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: getMappedRange() method](Web-API-GPUBuffer-getMappedRange--3d6348108c.md) · [GPUDevice: createBuffer() method](Web-API-GPUDevice-createBuffer--014d069a8f.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapAsync) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/mapasync/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/mapasync/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUBuffer.mapAsync`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`mapAsync()`** method of the
[GPUBuffer](Web-API-GPUBuffer--a36108a734.md) interface maps the specified range of the `GPUBuffer`. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the `GPUBuffer`'s content is ready to be accessed. While the `GPUBuffer` is mapped it cannot be used in any GPU commands.

Once the buffer is successfully mapped (which can be checked via [GPUBuffer.mapState](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapState)), calls to [GPUBuffer.getMappedRange()](Web-API-GPUBuffer-getMappedRange--3d6348108c.md) will return an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the `GPUBuffer`'s current values, to be read and updated by JavaScript as required.

When you have finished working with the `GPUBuffer` values, call [GPUBuffer.unmap()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/unmap) to unmap it, making it accessible to the GPU again.

## Syntax

```js-nolint
mapAsync(mode)
mapAsync(mode, offset, size)
```

### Parameters

- `mode`
  - : A [bitwise flag](https://developer.mozilla.org/en-US/docs/Glossary/bitwise%20flags) that specifies whether the `GPUBuffer` is mapped for reading or writing. Possible values are:
    - `GPUMapMode.READ`
      - : The `GPUBuffer` is mapped for reading. Values can be read, but any changes made to the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) returned by [GPUBuffer.getMappedRange()](Web-API-GPUBuffer-getMappedRange--3d6348108c.md) will be discarded once [GPUBuffer.unmap()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/unmap) is called.

        Read-mode mapping can only be used on `GPUBuffer`s that have a usage of `GPUBufferUsage.MAP_READ` set on them (i.e., when created with [GPUDevice.createBuffer()](Web-API-GPUDevice-createBuffer--014d069a8f.md)).

    - `GPUMapMode.WRITE`
      - : The `GPUBuffer` is mapped for writing. Values can be read and updated — any changes made to the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) returned by [GPUBuffer.getMappedRange()](Web-API-GPUBuffer-getMappedRange--3d6348108c.md) will be saved to the `GPUBuffer` once [GPUBuffer.unmap()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/unmap) is called.

        Write-mode mapping can only be used on `GPUBuffer`s that have a usage of `GPUBufferUsage.MAP_WRITE` set on them (i.e., when created with [GPUDevice.createBuffer()](Web-API-GPUDevice-createBuffer--014d069a8f.md)).

- `offset` *[optional]*
  - : A number representing the offset, in bytes, from the start of the buffer to the start of the range to be mapped. If `offset` is omitted, it defaults to 0.
- `size` *[optional]*
  - : A number representing the size, in bytes, of the range to be mapped. If `size` is omitted, the range mapped extends to the end of the `GPUBuffer`.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) when the `GPUBuffer`'s content is ready to be accessed.

### Validation

The following criteria must be met when calling **`mapAsync()`**, otherwise an `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown, the promise is rejected, and a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated:

- `offset` is a multiple of 8.
- The total range to be mapped (`size` if specified, or [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size) - `offset` if not) is a multiple of 4.
- The total range to be mapped is inside the bounds of the `GPUBuffer`.
- If mode is `GPUMapMode.READ`, the `GPUBuffer` has a usage of `GPUBufferUsage.MAP_READ`.
- If mode is `GPUMapMode.WRITE`, the `GPUBuffer` has a usage of `GPUBufferUsage.MAP_WRITE`.

## Examples

See the [main `GPUBuffer` page](Web-API-GPUBuffer--a36108a734.md) for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapAsync)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapAsync)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
