---
title: MDN — WritableStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WritableStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3819691132866c6d4ee8cf273d652b51d5309fed44cb512b09b2f63f4f0aeac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — WritableStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Streams API](Web-API-Streams_API--78e05f2d60.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [WritableStream: WritableStream() constructor](Web-API-WritableStream-WritableStream--2e0b6a1009.md) · [WritableStream: close() method](Web-API-WritableStream-close--c02b5e7074.md) · [WritableStream: getWriter() method](Web-API-WritableStream-getWriter--b7955b8742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/writablestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/writablestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WritableStream`

## Reference text

*[worker availability: see upstream page]*

The **`WritableStream`** interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) provides a standard abstraction for writing streaming data to a destination, known as a sink.
This object comes with built-in backpressure and queuing.

`WritableStream` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Constructor

- [WritableStream()](Web-API-WritableStream-WritableStream--2e0b6a1009.md)
  - : Creates a new `WritableStream` object.

## Instance properties

- [WritableStream.locked](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/locked) *[read-only]*
  - : A boolean indicating whether the `WritableStream` is locked to a writer.

## Instance methods

- [WritableStream.abort()](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/abort)
  - : Aborts the stream, signaling that the producer can no longer successfully write to the stream and it is to be immediately moved to an error state, with any queued writes discarded.
- [WritableStream.close()](Web-API-WritableStream-close--c02b5e7074.md)
  - : Closes the stream.
- [WritableStream.getWriter()](Web-API-WritableStream-getWriter--b7955b8742.md)
  - : Returns a new instance of [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md) and locks the stream to that instance. While the stream is locked, no other writer can be acquired until this one is released.

## Examples

The following example illustrates several features of this interface. It creates the `WritableStream` with a custom sink. It then calls the stream's `getWriter()` method, which returns an instance of [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md). Next, several strings are written to the stream. Finally, `close()` returns a promise that resolves when all the writes have successfully completed.

```js
const writableStream = new WritableStream(
  // Implement the sink
  {
    write(chunk) {
      const textElement = document.getElementById("text-output");
      textElement.textContent += chunk;
    },
  },
);

const writer = writableStream.getWriter();

try {
  writer.write("Hello, ");
  writer.write("world!\n");
  writer.write("This has been a demo!\n");

  await writer.close(); // wait for all chunks to be written
  console.log("All chunks written");
} catch (error) {
  console.error("Stream error: ", error);
}
```

This example does not support the [backpressure](Web-API-Streams_API-Concepts--1cad36b13f.md) feature of Streams.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream)

## See also

- [Streams—The Definitive Guide](https://web.dev/articles/streams)
