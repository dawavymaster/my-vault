---
title: 'MDN — ReadableByteStreamController: close() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/close
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f8e194367856717b3d95618fd689ecfe289612bb2d98389e16ae5c52f726bf85
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — ReadableByteStreamController: close() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableByteStreamController: byobRequest property](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) · [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) · [ReadableStreamBYOBReader: read() method](Web-API-ReadableStreamBYOBReader-read--e2c0353ff4.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/close) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/close/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/close/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ReadableByteStreamController.close`

## Reference text

*[worker availability: see upstream page]*

The **`close()`** method of the [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) interface closes the associated stream.

This might be called by the underlying source when its data source has been exhausted/completed.

> [!NOTE]
> Readers will still be able to read any previously-enqueued chunks from the stream, but once those are read, the stream will become closed.
> However if there is an outstanding and partially written [byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) when `close()` is called, the stream will be errored.

## Syntax

```js-nolint
close()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the source object is not a `ReadableByteStreamController`, it is already closed, or the stream is not readable for some other reason.

## Examples

The example in [Using readable byte streams > Creating a readable socket push byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) how we might close the stream when there is no more data.

The relevant code is reproduced below.
This relies on the hypothetical `readInto()` method returning 0 bytes only when there is no more data.

```js
bytesRead = socket.readInto(v.buffer, v.byteOffset, v.byteLength);
if (bytesRead === 0) {
  controller.close();
}
```

After calling close, the stream will be closed, and any consumers signaled.
For example if using a [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) any [read()](Web-API-ReadableStreamBYOBReader-read--e2c0353ff4.md) requests would resolve with `done: true` and the promise from [ReadableStreamBYOBReader.closed](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/closed) would also be resolved.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/close)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/close)

## See also

- [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
- [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md)
