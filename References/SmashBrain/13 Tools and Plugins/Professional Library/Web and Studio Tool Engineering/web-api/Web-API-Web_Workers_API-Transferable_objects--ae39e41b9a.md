---
title: MDN — Transferable objects
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24a95367020af657b0d2d1c6d5f68b274151bde71e499dd9f58101cb1127a5f2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 522
---

# MDN — Transferable objects

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioData](Web-API-AudioData--30f7a6d2d5.md) · [DedicatedWorkerGlobalScope: postMessage() method](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md) · [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MessagePort](Web-API-MessagePort--5fbb540541.md) · [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/transferable_objects/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_workers_api/transferable_objects/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Workers API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Transferable_objects)

**Transferable objects** are objects that own resources that can be _transferred_ from one context to another, ensuring that the resources are only available in one context at a time.
Following a transfer, the original object is no longer usable; it no longer points to the transferred resource, and any attempt to read or write the object will throw an exception.

_Transferable objects_ are commonly used to share resources that can only be safely exposed to a single JavaScript thread at a time.
For example, an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) is a transferable object that owns a block of memory.
When such a buffer is transferred between threads, the associated memory resource is detached from the original buffer and attached to the buffer object created in the new thread.
The buffer object in the original thread is no longer usable because it no longer owns a memory resource.

Transferring may also be used when creating deep copies of objects with [structuredClone()](Web-API-WorkerGlobalScope-structuredClone--afa1b83751.md).
Following the cloning operation, the transferred resources are moved rather than copied to the cloned object.

For both `postMessage()` and `structuredClone()`, transferred resources have to be attached to the data object, otherwise they would not be available on the receiving end, because the transferable array only indicates how certain resources should be sent, but does not actually send them (although they would always be detached).

The mechanism used to transfer an object's resources depends on the object.
For example, when an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) is transferred between threads, the memory resource that it points to is _literally_ moved between contexts in a fast and efficient zero-copy operation.
Other objects may be transferred by copying the associated resource and then deleting it from the old context.

Not all objects are transferable.
A list of transferable objects is [provided below](#supported_objects).

## Transferring objects between threads

The code below demonstrates how transferring works when sending a message from a main thread to a [web worker thread](https://developer.mozilla.org/en-US/docs/Web/API/Web%20Workers%20API).
The [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) is copied (duplicated) in the worker while its buffer is transferred.
After transfer any attempt to read or write `uInt8Array` from the main thread will throw, but you can still check the `byteLength` to confirm it is now zero.

```js
// Create an 8MB "file" and fill it. 8MB = 1024 * 1024 * 8 B
const uInt8Array = new Uint8Array(1024 * 1024 * 8).map((v, i) => i);
console.log(uInt8Array.byteLength); // 8388608

// Transfer the underlying buffer to a worker
worker.postMessage(uInt8Array, [uInt8Array.buffer]);
console.log(uInt8Array.byteLength); // 0
```

> [!NOTE]
> [Typed arrays](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) like [Int32Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Int32Array--1821772d62.md) and [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md), are [serializable](https://developer.mozilla.org/en-US/docs/Glossary/serializable%20object), but not transferable.
> However their underlying buffer is an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), which is a transferable object.
> We could have sent `uInt8Array.buffer` in the data parameter, but not `uInt8Array` in the transfer array.

## Transferring during a cloning operation

The code below shows a `structuredClone()` operation where the underlying buffer is copied from the original object to the clone.

```js
const original = new Uint8Array(1024);
const clone = structuredClone(original);
console.log(original.byteLength); // 1024
console.log(clone.byteLength); // 1024

original[0] = 1;
console.log(clone[0]); // 0

// Transferring the Uint8Array would throw an exception as it is not a transferable object
// const transferred = structuredClone(original, {transfer: [original]});

// We can transfer Uint8Array.buffer.
const transferred = structuredClone(original, { transfer: [original.buffer] });
console.log(transferred.byteLength); // 1024
console.log(transferred[0]); // 1

// After transferring Uint8Array.buffer cannot be used.
console.log(original.byteLength); // 0
```

## Supported objects

Interfaces that can be transferred should include this information in their introduction.

Some of the items that various specifications indicate can be _transferred_ are listed below (this list may not be exhaustive!):

- [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
- [AudioData](Web-API-AudioData--30f7a6d2d5.md)
- [ImageBitmap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitmap)
- [MediaSourceHandle](Web-API-MediaSourceHandle--a213206bfc.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
- [MessagePort](Web-API-MessagePort--5fbb540541.md)
- [MIDIAccess](https://developer.mozilla.org/en-US/docs/Web/API/MIDIAccess)
- [OffscreenCanvas](Web-API-OffscreenCanvas--892de2c177.md)
- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [TransformStream](Web-API-TransformStream--11290d7e0d.md)
- [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md)
- [WebTransportReceiveStream](Web-API-WebTransportReceiveStream--a593ba8921.md)
- [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md)
- [WritableStream](Web-API-WritableStream--fdacad6a88.md)

> [!NOTE]
> Transferable objects are marked up in [Web IDL files](https://github.com/w3c/webref/tree/main/ed/idl) with the attribute `[Transferable]`.
> Browser support may be indicated in the respective object's compatibility information by the `transferable` subfeature (see [`RTCDataChannel`](Web-API-RTCDataChannel--672000652b.md) for an example).

## See also

- [Transferable Objects: Lightning Fast!](https://developer.chrome.com/blog/transferable-objects-lightning-fast/)
- [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
- [Transferable objects in the HTML specification](https://html.spec.whatwg.org/multipage/structured-data.html#transferable-objects)
- [DedicatedWorkerGlobalScope.postMessage()](Web-API-DedicatedWorkerGlobalScope-postMessage--3280c83f24.md)
