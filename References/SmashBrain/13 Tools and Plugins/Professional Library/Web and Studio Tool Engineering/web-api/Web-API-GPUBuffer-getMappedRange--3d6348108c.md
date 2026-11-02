---
title: 'MDN — GPUBuffer: getMappedRange() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/getMappedRange
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 946ecc8e3a4c9b0fdbf96a3859af20de344cea4a49072f88be245375475ee562
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 257
---

# MDN — GPUBuffer: getMappedRange() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: mapAsync() method](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) · [ArrayBuffer.prototype.transfer()](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer-transfer--a6d5f9b0a5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/getMappedRange) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/getmappedrange/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/getmappedrange/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUBuffer.getMappedRange`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`getMappedRange()`** method of the
[GPUBuffer](Web-API-GPUBuffer--a36108a734.md) interface returns an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the mapped contents of the `GPUBuffer` in the specified range.

This can only happen once the `GPUBuffer` has been successfully mapped with [GPUBuffer.mapAsync()](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) (this can be checked via [GPUBuffer.mapState](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapState)). While the `GPUBuffer` is mapped it cannot be used in any GPU commands.

When you have finished working with the `GPUBuffer` values, call [GPUBuffer.unmap()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/unmap) to unmap it, making it accessible to the GPU again. A `TypeError` is thrown if an attempt is made to detach the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) in any way other than via [GPUBuffer.unmap()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/unmap), such as by calling [transfer()](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer-transfer--a6d5f9b0a5.md).

## Syntax

```js-nolint
getMappedRange()
getMappedRange(offset)
getMappedRange(offset, size)
```

### Parameters

- `offset` *[optional]*
  - : A number representing the offset, in bytes, from the start of the `GPUBuffer`'s mapped range to the start of the range to be returned in the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md). If `offset` is omitted, it defaults to 0.
- `size` *[optional]*
  - : A number representing the size, in bytes, of the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) to return. If `size` is omitted, the range extends to the end of the `GPUBuffer`'s mapped range.

### Return value

An [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md).

### Validation

The following criteria must be met when calling **`getMappedRange()`**, otherwise an `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md) is thrown:

- `offset` is a multiple of 8.
- The total range to be mapped (`size` if specified, or mapped range length - `offset` if not) is a multiple of 4.
- The total range is inside the bounds of the mapped range and does not overlap with the [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) ranges specified by any other active `getMappedRange()` calls.

## Examples

See the [main `GPUBuffer` page](Web-API-GPUBuffer--a36108a734.md) for an example.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/getMappedRange)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/getMappedRange)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
