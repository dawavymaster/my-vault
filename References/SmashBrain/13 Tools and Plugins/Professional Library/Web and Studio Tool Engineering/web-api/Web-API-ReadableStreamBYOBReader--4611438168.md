---
title: MDN — ReadableStreamBYOBReader
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0a37f3d161d2dcf069a7954e08430fc65a0ec21151210bceb12bd5cd9b084cae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 649
---

# MDN — ReadableStreamBYOBReader

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [ReadableStream: getReader() method](Web-API-ReadableStream-getReader--e576c6161e.md) · [ReadableStreamBYOBReader: cancel() method](Web-API-ReadableStreamBYOBReader-cancel--946dc839a1.md) · [ReadableStreamBYOBReader: read() method](Web-API-ReadableStreamBYOBReader-read--e2c0353ff4.md) · [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobreader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobreader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReadableStreamBYOBReader`

## Reference text

*[worker availability: see upstream page]*

The `ReadableStreamBYOBReader` interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) defines a reader for a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that supports zero-copy reading from an underlying byte source.
It is used for efficient copying from underlying sources where the data is delivered as an "anonymous" sequence of bytes, such as files.

An instance of this reader type should usually be obtained by calling [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md) on the stream, specifying `mode: "byob"` in the options parameter.
The readable stream must have an _underlying byte source_. In other words, it must have been [constructed](Web-API-ReadableStream-ReadableStream--98b96e3376.md) specifying an underlying source with [`type: "bytes"`](Web-API-ReadableStream-ReadableStream--98b96e3376.md).

Using this kind of reader, a [`read()`](Web-API-ReadableStreamBYOBReader-read--e2c0353ff4.md) request when the readable stream's internal queues are empty will result in a zero copy transfer from the underlying source (bypassing the stream's internal queues).
If the internal queues are not empty, a `read()` will satisfy the request from the buffered data.

Note that the methods and properties are similar to those for the default reader ([ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md)).
The `read()` method differs in that it provides a view into which data should be written.

## Constructor

- [ReadableStreamBYOBReader()](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/ReadableStreamBYOBReader)
  - : Creates and returns a `ReadableStreamBYOBReader` object instance.

## Instance properties

- [ReadableStreamBYOBReader.closed](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/closed) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills when the stream closes, or rejects if the stream throws an error or the reader's lock is released. This property enables you to write code that responds to an end to the streaming process.

## Instance methods

- [ReadableStreamBYOBReader.cancel()](Web-API-ReadableStreamBYOBReader-cancel--946dc839a1.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the stream is canceled. Calling this method signals a loss of interest in the stream by a consumer. The supplied `reason` argument will be given to the underlying source, which may or may not use it.
- [ReadableStreamBYOBReader.read()](Web-API-ReadableStreamBYOBReader-read--e2c0353ff4.md)
  - : Passes a view into which data must be written, and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with the next chunk in the stream or rejects with an indication that the stream is closed or has errored.
- [ReadableStreamBYOBReader.releaseLock()](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/releaseLock)
  - : Releases the reader's lock on the stream.

## Examples

The example below is taken from the live examples in [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md).

First create the reader using [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md) on the stream, specifying `mode: "byob"` in the options parameter.
As this is a "Bring Your Own Buffer" reader, we also need to create an `ArrayBuffer` to read into.

```js
const reader = stream.getReader({ mode: "byob" });
let buffer = new ArrayBuffer(200);
```

A function that uses the reader is shown below.
This calls the `read()` method recursively to read data into the buffer.
The method takes a [`Uint8Array`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) [typed array](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) which is a view over the part of the original array buffer that has not yet been written.
The parameters of the view are calculated from the data that was received in previous calls, which define an offset into the original array buffer.

```js
readStream(reader);

function readStream(reader) {
  let bytesReceived = 0;
  let offset = 0;

  // read() returns a promise that resolves when a value has been received
  reader
    .read(new Uint8Array(buffer, offset, buffer.byteLength - offset))
    .then(function processText({ done, value }) {
      // Result objects contain two properties:
      // done  - true if the stream has already given all its data.
      // value - some data. Always undefined when done is true.

      if (done) {
        logConsumer(`readStream() complete. Total bytes: ${bytesReceived}`);
        return;
      }

      buffer = value.buffer;
      offset += value.byteLength;
      bytesReceived += value.byteLength;

      logConsumer(
        `Read ${value.byteLength} (${bytesReceived}) bytes: ${value}`,
      );
      result += value;

      // Read some more, and call this function again
      return reader
        .read(new Uint8Array(buffer, offset, buffer.byteLength - offset))
        .then(processText);
    });
}
```

When there is no more data in the stream, the `read()` method resolves with an object with the property `done` set to `true`, and the function returns.

The [ReadableStreamBYOBReader.closed](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader/closed) property returns a promise that can be used to monitor for the stream being closed or errored, or the reader lock being released.

```js
reader.closed
  .then(() => {
    // Resolved - code to handle stream closing
  })
  .catch(() => {
    // Rejected - code to handle error
  });
```

To cancel the stream call [ReadableStreamBYOBReader.cancel()](Web-API-ReadableStreamBYOBReader-cancel--946dc839a1.md), optionally specifying a _reason_.
This returns a promise that will resolve when the stream has been canceled.
When the stream is canceled the controller will in turn call `cancel()` on the underlying source, passing in the optional reason.

The example code in [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) calls the cancel method when a button is pressed, as shown:

```js
button.addEventListener("click", () => {
  reader.cancel("user choice").then(() => console.log("cancel complete"));
});
```

The consumer can also call `releaseLock()` to release the reader's hold on the stream, but only when no read is pending:

```js
reader.releaseLock();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBReader)

## See also

- [Streams API concepts](Web-API-Streams_API--78e05f2d60.md)
- [Using readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
- [Web-streams-polyfill](https://github.com/MattiasBuelens/web-streams-polyfill)
