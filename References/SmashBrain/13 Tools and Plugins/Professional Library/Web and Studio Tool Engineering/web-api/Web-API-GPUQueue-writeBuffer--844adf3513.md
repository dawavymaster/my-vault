---
title: 'MDN — GPUQueue: writeBuffer() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 45ac732cf043a05de8e71f054319c0968949faf36fb732c71d81273d0ba25fd0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 383
---

# MDN — GPUQueue: writeBuffer() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) · [GPUBuffer: mapAsync() method](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) · [GPUValidationError](Web-API-GPUValidationError--69eb670551.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/writebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpuqueue/writebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.GPUQueue.writeBuffer`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`writeBuffer()`** method of the
[GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) interface writes a provided data source into a given [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).

This is a convenience function, which provides an alternative to setting buffer data via buffer mapping and buffer-to-buffer copies. It lets the user agent determine the most efficient way to copy the data over.

## Syntax

```js-nolint
writeBuffer(buffer, bufferOffset, data, dataOffset, size)
```

### Parameters

- `buffer`
  - : A [GPUBuffer](Web-API-GPUBuffer--a36108a734.md) object representing the buffer to write data to.
- `bufferOffset`
  - : A number representing the offset, in bytes, to start writing the data at inside the [GPUBuffer](Web-API-GPUBuffer--a36108a734.md).
- `data`
  - : An object representing the data source to write into the [GPUBuffer](Web-API-GPUBuffer--a36108a734.md). This can be an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), or [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md).
- `dataOffset` *[optional]*
  - : A number representing the offset to start writing the data from inside the data source. This value is a number of elements if `data` is a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), and a number of bytes if not. If omitted, `dataOffset` defaults to 0.
- `size` *[optional]*
  - : A number representing the size of the content to write from `data` to `buffer`. This value is a number of elements if `data` is a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md), and a number of bytes if not. If omitted, `size` will be equal to the overall size of `data`, minus `dataOffset`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The method throws an `OperationError` if the following criteria are not met:
    - The size of `data` is equal to or greater than 0.
    - `dataOffset` is equal to or smaller than the size of `data`.
    - The size of `data` (when converted to bytes, in the case of `TypedArray`s) is a multiple of 4.

### Validation

The following criteria must be met when calling **`writeBuffer()`**, otherwise a [GPUValidationError](Web-API-GPUValidationError--69eb670551.md) is generated and the [GPUQueue](Web-API-GPUQueue--2b1ea7bc7d.md) becomes invalid:

- `buffer` is available for use, i.e., not unavailable (`GPUBuffer`s are unavailable if they are currently [mapped](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md)) or destroyed (with the [GPUBuffer.destroy()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/destroy) method).
- The `buffer`'s [GPUBuffer.usage](Web-API-GPUBuffer-usage--6c1680c097.md) includes the `GPUBufferUsage.COPY_DST` flag.
- `bufferOffset`, when converted to bytes, is a multiple of 4.
- The size of `data` - `dataOffset` + `bufferOffset`, when converted to bytes, is equal to or less than the `buffer`'s [GPUBuffer.size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size).

## Examples

In our [basic render demo](https://mdn.github.io/dom-examples/webgpu-render-demo/), we define some vertex data in a [Float32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Float32Array--86f60272ac.md) that we'll use to draw a triangle:

```js
const vertices = new Float32Array([
  0.0, 0.6, 0, 1, 1, 0, 0, 1, -0.5, -0.6, 0, 1, 0, 1, 0, 1, 0.5, -0.6, 0, 1, 0,
  0, 1, 1,
]);
```

To use this data in a render pipeline, we need to put it into a [GPUBuffer](Web-API-GPUBuffer--a36108a734.md). First we'll create the buffer:

```js
const vertexBuffer = device.createBuffer({
  size: vertices.byteLength, // make it big enough to store vertices in
  usage: GPUBufferUsage.VERTEX | GPUBufferUsage.COPY_DST,
});
```

To get the data into the buffer we can use `writeBuffer()`:

```js
device.queue.writeBuffer(vertexBuffer, 0, vertices, 0, vertices.length);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUQueue/writeBuffer)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
