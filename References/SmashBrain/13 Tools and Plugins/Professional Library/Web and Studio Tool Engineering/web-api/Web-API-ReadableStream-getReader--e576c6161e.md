---
title: 'MDN — ReadableStream: getReader() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/getReader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33364f794089dc76f0b66cd1a93c1b9f46256ec73f795f7b3a2c60e8f4ec177a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 289
---

# MDN — ReadableStream: getReader() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) · [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/getReader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/getreader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/getreader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ReadableStream.getReader`

## Reference text

*[worker availability: see upstream page]*

The **`getReader()`** method of the [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) interface creates a reader and locks the stream to it.
While the stream is locked, no other reader can be acquired until this one is released.

## Syntax

```js-nolint
getReader()
getReader(options)
```

### Parameters

- `options` *[optional]*
  - : An object containing the following properties:
    - `mode` *[optional]*
      - : A property that specifies the type of reader to create.
        Values can be:
        - `"byob"`, which results in a [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) being created that can read readable byte streams (streams that support zero-copy transfer from an underlying byte source to the reader when internal stream buffers are empty).
        - `undefined` (or not specified at all — this is the default), which results in a [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) being created that can read individual chunks from a stream.

### Return value

A [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) or [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) object instance, depending on the `mode` value.

### Exceptions

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the provided mode value is not `"byob"` or `undefined`.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the stream you are trying to create a reader for is already locked, or not a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).
    This is also thrown if a BYOB reader is requested and the stream controller is not a [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) (the stream was not [constructed](Web-API-ReadableStream-ReadableStream--98b96e3376.md) as an underlying source with [`type="bytes"`](Web-API-ReadableStream-ReadableStream--98b96e3376.md)).

## Examples

In the following simple example, a previously-created custom `ReadableStream` is read using a [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) created using `getReader()`.
(see our [Simple random stream example](https://mdn.github.io/dom-examples/streams/simple-random-stream/) for the full code).
Each chunk is read sequentially and output to the UI, until the stream has finished being read, at which point we return out of the recursive function and print the entire stream to another part of the UI.

```js
function fetchStream() {
  const reader = stream.getReader();
  let charsReceived = 0;

  // read() returns a promise that resolves
  // when a value has been received
  reader.read().then(function processText({ done, value }) {
    // Result objects contain two properties:
    // done  - true if the stream has already given you all its data.
    // value - some data. Always undefined when done is true.
    if (done) {
      console.log("Stream complete");
      para.textContent = result;
      return;
    }

    // value for fetch streams is a Uint8Array
    charsReceived += value.length;
    const chunk = value;
    let listItem = document.createElement("li");
    listItem.textContent = `Received ${charsReceived} characters so far. Current chunk = ${chunk}`;
    list2.appendChild(listItem);

    result += chunk;

    // Read some more, and call this function again
    return reader.read().then(processText);
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/getReader)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/getReader)

## See also

- [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md) constructor
- [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md)
- [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md)
- [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
- [Using readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
