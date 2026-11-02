---
title: MDN — GPUBuffer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: adc1017861dba421cd7a393dab939cff8ae61ff50fb12a641c0a3ec13197ff14
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 253
---

# MDN — GPUBuffer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [GPUBuffer: getMappedRange() method](Web-API-GPUBuffer-getMappedRange--3d6348108c.md) · [GPUBuffer: mapAsync() method](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) · [GPUBuffer: usage property](Web-API-GPUBuffer-usage--6c1680c097.md) · [GPUDevice: createBuffer() method](Web-API-GPUDevice-createBuffer--014d069a8f.md) · [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/gpubuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.GPUBuffer`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`GPUBuffer`** interface of the [WebGPU API](https://developer.mozilla.org/en-US/docs/Web/API/WebGPU%20API) represents a block of memory that can be used to store raw data to use in GPU operations.

A `GPUBuffer` object instance is created using the [GPUDevice.createBuffer()](Web-API-GPUDevice-createBuffer--014d069a8f.md) method.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer)

## Instance properties

- [label](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/label)
  - : A string providing a label that can be used to identify the object, for example in
    [GPUError](https://developer.mozilla.org/en-US/docs/Web/API/GPUError) messages or console warnings.
- [mapState](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/mapState) *[read-only]*
  - : An enumerated value representing the mapped state of the `GPUBuffer`.
- [size](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/size) *[read-only]*
  - : A number representing the length of the `GPUBuffer`'s memory allocation, in bytes.
- [usage](Web-API-GPUBuffer-usage--6c1680c097.md) *[read-only]*
  - : The [bitwise flags](https://developer.mozilla.org/en-US/docs/Glossary/bitwise%20flags) representing the allowed usages of the `GPUBuffer`.

## Instance methods

- [destroy()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/destroy)
  - : Destroys the `GPUBuffer`.
- [getMappedRange()](Web-API-GPUBuffer-getMappedRange--3d6348108c.md)
  - : Returns an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the mapped contents of the `GPUBuffer` in the specified range.
- [mapAsync()](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md)
  - : Maps the specified range of the `GPUBuffer`. Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the `GPUBuffer`'s content is ready to be accessed with [GPUBuffer.getMappedRange()](Web-API-GPUBuffer-getMappedRange--3d6348108c.md).
- [unmap()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/unmap)
  - : Unmaps the mapped range of the `GPUBuffer`, making its contents available for use by the GPU again.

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

Later on, once the `stagingBuffer` contains the results of the GPU computation, a combination of `GPUBuffer` methods are used to read the data back to JavaScript so that it can then be logged to the console:

- [GPUBuffer.mapAsync()](Web-API-GPUBuffer-mapAsync--5a27c7f1ee.md) is used to map the `GPUBuffer` for reading.
- [GPUBuffer.getMappedRange()](Web-API-GPUBuffer-getMappedRange--3d6348108c.md) is used to return an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) containing the `GPUBuffer`'s contents.
- [GPUBuffer.unmap()](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer/unmap) is used to unmap the `GPUBuffer` again, once we have read the content into JavaScript as needed.

```js
// map staging buffer to read results back to JS
await stagingBuffer.mapAsync(
  GPUMapMode.READ,
  0, // Offset
  BUFFER_SIZE, // Length
);

const copyArrayBuffer = stagingBuffer.getMappedRange(0, BUFFER_SIZE);
const data = copyArrayBuffer.slice(0);
stagingBuffer.unmap();
console.log(new Float32Array(data));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/GPUBuffer)

## See also

- The [WebGPU API](Web-API-WebGPU_API--c9eb713b36.md)
