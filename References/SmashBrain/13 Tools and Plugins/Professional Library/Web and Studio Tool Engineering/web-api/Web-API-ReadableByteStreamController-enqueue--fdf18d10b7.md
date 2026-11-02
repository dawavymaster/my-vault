---
title: 'MDN — ReadableByteStreamController: enqueue() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/enqueue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c5eb996be2c6037b8ae5e8c4deebafa087ba0c0d7795d7415d2c0a39118d82be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — ReadableByteStreamController: enqueue() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableByteStreamController: byobRequest property](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/enqueue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/enqueue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/enqueue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ReadableByteStreamController.enqueue`

## Reference text

*[worker availability: see upstream page]*

The **`enqueue()`** method of the [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) interface enqueues a given chunk on the associated readable byte stream (the chunk is transferred into the stream's internal queues).

This should only be used to transfer data to the queue when [byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) is `null`.

## Syntax

```js-nolint
enqueue(chunk)
```

### Parameters

- `chunk`
  - : The chunk to enqueue.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the source object is not a `ReadableByteStreamController`, or the stream cannot be read for some other reason, or the chunk is not an object, or the chunk's internal array buffer is non-existent, zero-length, or detached.
    It is also thrown if the stream has been closed.

## Examples

The example in [Using readable byte streams > Creating a readable socket push byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) shows how you can use `enqueue()` to copy data to the stream if there is no outstanding [byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md).
If there is a `byobRequest` then it should be used!

The code below shows data being read into an `ArrayBuffer` using a "hypothetical" `socket.readInto()` method and then enqueued (but only if data was actually copied):

```js
const buffer = new ArrayBuffer(DEFAULT_CHUNK_SIZE);
bytesRead = socket.readInto(buffer, 0, DEFAULT_CHUNK_SIZE);
if (bytesRead === 0) {
  controller.close();
} else {
  controller.enqueue(new Uint8Array(buffer, 0, bytesRead));
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/enqueue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/enqueue)

## See also

- [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
- [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md)
