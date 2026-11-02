---
title: MDN — ArrayBuffer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6769d8fcfa46541941bbae239cf51273da159c4508e3d223c163b6323d671524
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 771
---

# MDN — ArrayBuffer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Base64](../glossary/Glossary-Base64--04edb03913.md) · [ServiceWorker: postMessage() method](../web-api/Web-API-ServiceWorker-postMessage--8c096ec69d.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) · [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md) · [The structured clone algorithm](../web-api/Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md) · [Transferable objects](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/arraybuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/arraybuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.ArrayBuffer`

## Reference text

The **`ArrayBuffer`** object is used to represent a generic raw binary data buffer.

It is an array of bytes, often referred to in other languages as a "byte array". You cannot directly manipulate the contents of an `ArrayBuffer`; instead, you create one of the [typed array objects](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or a [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) object which represents the buffer in a specific format, and use that to read and write the contents of the buffer.

The [`ArrayBuffer()`](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-ArrayBuffer--a82dee2ddb.md) constructor creates a new `ArrayBuffer` of the given length in bytes. You can also get an array buffer from existing data, for example, from a [Base64](../glossary/Glossary-Base64--04edb03913.md) string or [from a local file](https://developer.mozilla.org/en-US/docs/Web/API/FileReader/readAsArrayBuffer).

`ArrayBuffer` is a [transferable object](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Description

### Resizing ArrayBuffers

`ArrayBuffer` objects can be made resizable by including the `maxByteLength` option when calling the [ArrayBuffer()](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-ArrayBuffer--a82dee2ddb.md) constructor. You can query whether an `ArrayBuffer` is resizable and what its maximum size is by accessing its [resizable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/resizable) and [maxByteLength](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/maxByteLength) properties, respectively. You can assign a new size to a resizable `ArrayBuffer` with a [resize()](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-resize--30f1aa24e7.md) call. New bytes are initialized to 0.

These features make resizing `ArrayBuffer`s more efficient — otherwise, you have to make a copy of the buffer with a new size. It also gives JavaScript parity with WebAssembly in this regard (Wasm linear memory can be resized with [`WebAssembly.Memory.prototype.grow()`](../webassembly/WebAssembly-Reference-JavaScript_interface-Memory-grow--04bd47db68.md)).

### Transferring ArrayBuffers

`ArrayBuffer` objects can be transferred between different execution contexts, like [Web Workers](../web-api/Web-API-Web_Workers_API--375311b38e.md) or [Service Workers](../web-api/Web-API-Service_Worker_API--dd1581f80f.md), using the [structured clone algorithm](../web-api/Web-API-Web_Workers_API-Structured_clone_algorithm--7ad2cc7a93.md). This is done by passing the `ArrayBuffer` as a [transferable object](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) in a call to [Worker.postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) or [ServiceWorker.postMessage()](../web-api/Web-API-ServiceWorker-postMessage--8c096ec69d.md). In pure JavaScript, you can also transfer the ownership of memory from one `ArrayBuffer` to another using its [transfer()](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-transfer--a6d5f9b0a5.md) or [transferToFixedLength()](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-transferToFix--4c19b18256.md) method.

When an `ArrayBuffer` is transferred, its original copy becomes _detached_ — this means it is no longer usable. At any moment, there will only be one copy of the `ArrayBuffer` that actually has access to the underlying memory. Detached buffers have the following behaviors:

- [byteLength](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/byteLength) becomes 0 (in both the buffer and the associated typed array views).
- Methods, such as [resize()](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-resize--30f1aa24e7.md) and [slice()](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-slice--931eb2236d.md), throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) when invoked. The associated typed array views' methods also throw a `TypeError`.

You can check whether an `ArrayBuffer` is detached by its [detached](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/detached) property.

## Constructor

- [ArrayBuffer()](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-ArrayBuffer--a82dee2ddb.md)
  - : Creates a new `ArrayBuffer` object.

## Static properties

- [`ArrayBuffer[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-Symbol-specie--8751ecbd78.md)
  - : The constructor function that is used to create derived objects.

## Static methods

- [ArrayBuffer.isView()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/isView)
  - : Returns `true` if `arg` is one of the ArrayBuffer views, such as [typed array objects](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or a [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md). Returns `false` otherwise.

## Instance properties

These properties are defined on `ArrayBuffer.prototype` and shared by all `ArrayBuffer` instances.

- [ArrayBuffer.prototype.byteLength](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/byteLength)
  - : The size, in bytes, of the `ArrayBuffer`. This is established when the array is constructed and can only be changed using the [ArrayBuffer.prototype.resize()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/resize) method if the `ArrayBuffer` is resizable.
- [ArrayBuffer.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `ArrayBuffer` instances, the initial value is the [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-ArrayBuffer--a82dee2ddb.md) constructor.
- [ArrayBuffer.prototype.detached](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/detached)
  - : Read-only. Returns `true` if the `ArrayBuffer` has been detached (transferred), or `false` if not.
- [ArrayBuffer.prototype.maxByteLength](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/maxByteLength)
  - : The read-only maximum length, in bytes, that the `ArrayBuffer` can be resized to. This is established when the array is constructed and cannot be changed.
- [ArrayBuffer.prototype.resizable](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/resizable)
  - : Read-only. Returns `true` if the `ArrayBuffer` can be resized, or `false` if not.
- `ArrayBuffer.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"ArrayBuffer"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [ArrayBuffer.prototype.resize()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/resize)
  - : Resizes the `ArrayBuffer` to the specified size, in bytes.
- [ArrayBuffer.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/slice)
  - : Returns a new `ArrayBuffer` whose contents are a copy of this `ArrayBuffer`'s bytes from `begin` (inclusive) up to `end` (exclusive). If either `begin` or `end` is negative, it refers to an index from the end of the array, as opposed to from the beginning.
- [ArrayBuffer.prototype.transfer()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/transfer)
  - : Creates a new `ArrayBuffer` with the same byte content as this buffer, then detaches this buffer.
- [ArrayBuffer.prototype.transferToFixedLength()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer/prototype/transferToFixedLength)
  - : Creates a new non-resizable `ArrayBuffer` with the same byte content as this buffer, then detaches this buffer.

## Examples

### Creating an ArrayBuffer

In this example, we create a 8-byte buffer with an [Int32Array](Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) view referring to the buffer:

```js
const buffer = new ArrayBuffer(8);
const view = new Int32Array(buffer);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/ArrayBuffer)

## See also

- [Polyfill of `ArrayBuffer` in `core-js`](https://github.com/zloirock/core-js#ecmascript-typed-arrays)
- [JavaScript typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) guide
- [SharedArrayBuffer](Web-JavaScript-Reference-Global_Objects-SharedArrayBuffer--6a0c8cb895.md)
- [RangeError: invalid array length](Web-JavaScript-Reference-Errors-Invalid_array_length--99901c9f9a.md)
