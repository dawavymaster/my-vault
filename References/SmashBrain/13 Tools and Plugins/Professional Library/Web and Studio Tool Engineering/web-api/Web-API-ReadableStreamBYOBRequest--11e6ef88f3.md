---
title: MDN — ReadableStreamBYOBRequest
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6850dc042640f3cfc5e13d078ac0a13574a2813a53dc2e1fc4658c0f5b25ca4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 685
---

# MDN — ReadableStreamBYOBRequest

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableByteStreamController: byobRequest property](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) · [ReadableByteStreamController: enqueue() method](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [ReadableStream: getReader() method](Web-API-ReadableStream-getReader--e576c6161e.md) · [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobrequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobrequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReadableStreamBYOBRequest`

## Reference text

*[worker availability: see upstream page]*

The **`ReadableStreamBYOBRequest`** interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) represents a "pull request" for data from an underlying source that will be made as a zero-copy transfer to a consumer (bypassing the stream's internal queues).

`ReadableStreamBYOBRequest` objects are created in "BYOB mode" when a consumer makes a request for data and the stream's internal queue is _empty_.
(The stream will resolve the consumer's request directly if it already has buffered data).
An underlying byte source can access active BYOB requests through its controller's [ReadableByteStreamController.byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) property, which will be set to `null` if there is no outstanding request.

An underlying source that supports "BYOB mode" should check for [ReadableByteStreamController.byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) and must use it for transferring data, if present.
If data arrives from the underlying source when [ReadableByteStreamController.byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) is `null`, it can be queued using [ReadableByteStreamController.enqueue()](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md).
This might happen when an underlying push source receives new data when the stream's internal buffers are not empty.

An underlying source uses the request by writing data to the BYOB request's [`view`](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view) and then calling [`respond()`](Web-API-ReadableStreamBYOBRequest-respond--fd32b80294.md), or by calling [`respondWithNewView()`](Web-API-ReadableStreamBYOBRequest-respondWithNewView--e036b26eb4.md) and passing a new view as an argument.
Note that the "new view" must actually be a view over the _same_ buffer as the original `view`, starting at the same offset.
This might be used to return a shorter buffer if the underlying source is unable to fill the entire original view.

Note that a [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) is only created for underlying sources when `type="bytes"` is specified for the source in the [`ReadableStream()` constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md).
"BYOB mode" is enabled when either [`autoAllocateChunkSize`](Web-API-ReadableStream-ReadableStream--98b96e3376.md) is specified in the [`ReadableController()` constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) or when using a [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) (typically constructed by calling [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md) with the argument `{ mode: 'byob' }`).

## Constructor

None. `ReadableStreamBYOBRequest` instance is created automatically by `ReadableByteStreamController` as needed.

## Instance properties

- [ReadableStreamBYOBRequest.view](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view) *[read-only]*
  - : Returns the current view.
    This is a view on a buffer that will be transferred to the consumer when `ReadableStreamBYOBRequest.respond()` is called.

## Instance methods

- [ReadableStreamBYOBRequest.respond()](Web-API-ReadableStreamBYOBRequest-respond--fd32b80294.md)
  - : Signals the associated readable byte stream that the specified number of bytes were written into the current [`view`](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view), which then causes the pending request from the consumer to be resolved.
    Note that after this method is called the `view` is transferred and no longer modifiable.
- [ReadableStreamBYOBRequest.respondWithNewView()](Web-API-ReadableStreamBYOBRequest-respondWithNewView--e036b26eb4.md)
  - : Signals to the associated readable byte stream view passed as an argument should be transferred to the consumer of the readable byte stream.
    This new view must use the same buffer as the original [`view`](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view), start at the same offset, and be the same length or shorter.
    Note that after this method is called the `view` is transferred and no longer modifiable.

## Examples

The following code is taken from the live example in [Using readable byte streams > Creating a readable socket push byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md).

A push underlying byte source with data to transfer should first check that [controller.byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) is non-`null`. Pul
A pull underlying byte source would only need this check if auto chunk allocation was not enabled and it was used with a default reader.

```js
if (controller.byobRequest) {
  /* code to transfer data */
}
```

There are two ways to read data into a `ReadableStreamBYOBRequest` and then transfer it.
The first is to write the data into the [ReadableStreamBYOBRequest.view](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view) property and then call [ReadableStreamBYOBRequest.respond()](Web-API-ReadableStreamBYOBRequest-respond--fd32b80294.md) to indicate the amount of data to be transferred.
After the operation the `byobRequest.view` is detached and the request should be discarded.

The code below shows this case using a hypothetical `readInto()` method to copy data into the view:

```js
const v = controller.byobRequest.view;
bytesRead = socket.readInto(v.buffer, v.byteOffset, v.byteLength);
controller.byobRequest.respond(bytesRead);
```

The other approach is to call [ReadableStreamBYOBRequest.respondWithNewView()](Web-API-ReadableStreamBYOBRequest-respondWithNewView--e036b26eb4.md) passing your own view on the same underlying backing data.
Note that this just another way of specifying the range of the underlying buffer/memory backing that is actually transferred.
The `respondWithNewView` equivalent to the code above would be:

```js
const v = controller.byobRequest.view;
bytesRead = socket.readInto(v.buffer, v.byteOffset, v.byteLength);
const newView = new Uint8Array(v.buffer, v.byteOffset, bytesRead);
controller.byobRequest.respondWithNewView(newView);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest)

## See also

- [Using readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
