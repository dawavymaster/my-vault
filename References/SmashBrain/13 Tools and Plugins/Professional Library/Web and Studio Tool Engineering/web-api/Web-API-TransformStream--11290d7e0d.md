---
title: MDN — TransformStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TransformStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0e6bf2315eb2c5120b4c900141a1173d1496c39f7db8193020ac86138684766e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 212
---

# MDN — TransformStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream: pipeThrough() method](Web-API-ReadableStream-pipeThrough--9a7947e485.md) · [Streams API](Web-API-Streams_API--78e05f2d60.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) · [TransformStream: TransformStream() constructor](Web-API-TransformStream-TransformStream--8c0bd7b8df.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TransformStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transformstream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transformstream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TransformStream`

## Reference text

*[worker availability: see upstream page]*

The **`TransformStream`** interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) represents a concrete implementation of the [pipe chain](Web-API-Streams_API-Concepts--1cad36b13f.md) _transform stream_ concept.

It may be passed to the [ReadableStream.pipeThrough()](Web-API-ReadableStream-pipeThrough--9a7947e485.md) method in order to transform a stream of data from one format into another.
For example, it might be used to decode (or encode) video frames, decompress data, or convert the stream from XML to JSON.

A transformation algorithm may be provided as an optional argument to the object constructor.
If not supplied, data is not modified when piped through the stream.

`TransformStream` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Constructor

- [TransformStream()](Web-API-TransformStream-TransformStream--8c0bd7b8df.md)
  - : Creates and returns a transform stream object, optionally specifying a transformation object and queuing strategies for the streams.

## Instance properties

- [TransformStream.readable](https://developer.mozilla.org/en-US/docs/Web/API/TransformStream/readable) *[read-only]*
  - : The `readable` end of a `TransformStream`.
- [TransformStream.writable](https://developer.mozilla.org/en-US/docs/Web/API/TransformStream/writable) *[read-only]*
  - : The `writable` end of a `TransformStream`.

## Instance methods

None

## Examples

### Anything-to-uint8array stream

In the following example, a transform stream passes through all chunks it receives as [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md) values.

```js
const transformContent = {
  start() {}, // required.
  async transform(chunk, controller) {
    chunk = await chunk;
    switch (typeof chunk) {
      case "object":
        // just say the stream is done I guess
        if (chunk === null) {
          controller.terminate();
        } else if (ArrayBuffer.isView(chunk)) {
          controller.enqueue(
            new Uint8Array(chunk.buffer, chunk.byteOffset, chunk.byteLength),
          );
        } else if (
          Array.isArray(chunk) &&
          chunk.every((value) => typeof value === "number")
        ) {
          controller.enqueue(new Uint8Array(chunk));
        } else if (
          typeof chunk.valueOf === "function" &&
          chunk.valueOf() !== chunk
        ) {
          this.transform(chunk.valueOf(), controller); // hack
        } else if ("toJSON" in chunk) {
          this.transform(JSON.stringify(chunk), controller);
        }
        break;
      case "symbol":
        controller.error("Cannot send a symbol as a chunk part");
        break;
      case "undefined":
        controller.error("Cannot send undefined as a chunk part");
        break;
      default:
        controller.enqueue(this.textencoder.encode(String(chunk)));
        break;
    }
  },
  flush() {
    /* do any destructor work here */
  },
};

class AnyToU8Stream extends TransformStream {
  constructor() {
    super({ ...transformContent, textencoder: new TextEncoder() });
  }
}
```

### Chaining multiple ReadableStreams together

This is a useful one, where multiple streams can be conjoined. Examples include building a PWA with progressive loading and progressive streaming.

```js
let responses = [/* conjoined response tree */];
let { readable, writable } = new TransformStream();

responses.reduce(
  (a, res, i, arr) =>
    a.then(() => res.pipeTo(writable, { preventClose: i + 1 !== arr.length })),
  Promise.resolve(),
);
```

Note that this is not resilient to other influences.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransformStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransformStream)

## See also

- [Streams—The Definitive Guide](https://web.dev/articles/streams)
