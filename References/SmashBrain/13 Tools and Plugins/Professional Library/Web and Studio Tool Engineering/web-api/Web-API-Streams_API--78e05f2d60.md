---
title: MDN — Streams API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Streams_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec9cb1d7fdcba632bb15e63947bb61b86607cac9fd68c319f9c3ffff8b793765
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 937
---

# MDN — Streams API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [ReadableStream: getReader() method](Web-API-ReadableStream-getReader--e576c6161e.md) · [ReadableStream: pipeThrough() method](Web-API-ReadableStream-pipeThrough--9a7947e485.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/streams_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/streams_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `['api.ReadableStream', 'api.WritableStream']`

## Reference text

[MDN DefaultAPISidebar — Streams](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API)*[worker availability: see upstream page]*

The Streams API allows JavaScript to programmatically access streams of data received over the network and process them as desired by the developer.

## Concepts and usage

Streaming involves breaking a resource that you want to receive over a network down into small chunks, then processing it bit by bit. Browsers already do this when receiving media assets — videos buffer and play as more of the content downloads, and sometimes you'll see images display gradually as more is loaded too.

But this capability has never been available to JavaScript before. Previously, if we wanted to process a resource of some kind (video, text file, etc.), we'd have to download the entire file, wait for it to be deserialized into a suitable format, then process all the data.

With the Streams API, you can start processing raw data with JavaScript bit by bit, as soon as it is available, without needing to generate a buffer, string, or blob.

[Source image: The basic concept of the stream API is data is fetched from the network in several data packets. The data is processed, and then sent to the browser in a stream of data packets.](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/concept.png)

There are more advantages too — you can detect when streams start or end, chain streams together, handle errors and cancel streams as required, and react to the speed at which the stream is being read.

The usage of Streams hinges on making responses available as streams. For example, the response body returned by a successful [fetch request](Web-API-Window-fetch--920006feb5.md) is a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that can be read by a reader created with [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md).

More complicated uses involve creating your own stream using the [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md) constructor, for example to process data inside a [service worker](Web-API-Service_Worker_API--dd1581f80f.md).

You can also write data to streams using [WritableStream](Web-API-WritableStream--fdacad6a88.md).

> [!NOTE]
> You can find a lot more details about the theory and practice of streams in our articles — [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md), [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md), [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md), and [Using writable streams](Web-API-Streams_API-Using_writable_streams--32855896d6.md).

## Stream interfaces

### Readable streams

- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
  - : Represents a readable stream of data. It can be used to handle response streams of the [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md), or developer-defined streams (e.g., a custom [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md) constructor).
- [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md)
  - : Represents a default reader that can be used to read stream data supplied from a network (e.g., a fetch request).
- [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md)
  - : Represents a controller allowing control of a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)'s state and internal queue. Default controllers are for streams that are not byte streams.

### Writable streams

- [WritableStream](Web-API-WritableStream--fdacad6a88.md)
  - : Provides a standard abstraction for writing streaming data to a destination, known as a sink. This object comes with built-in backpressure and queuing.
- [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md)
  - : Represents a default writable stream writer that can be used to write chunks of data to a writable stream.
- [WritableStreamDefaultController](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController)
  - : Represents a controller allowing control of a [WritableStream](Web-API-WritableStream--fdacad6a88.md)'s state. When constructing a `WritableStream`, the underlying sink is given a corresponding `WritableStreamDefaultController` instance to manipulate.

### Transform Streams

- [TransformStream](Web-API-TransformStream--11290d7e0d.md)
  - : Represents an abstraction for a stream object that transforms data as it passes through a [pipe chain](Web-API-Streams_API-Concepts--1cad36b13f.md) of stream objects.
- [TransformStreamDefaultController](https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController)
  - : Provides methods to manipulate the [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) and [WritableStream](Web-API-WritableStream--fdacad6a88.md) associated with a transform stream.

### Related stream APIs and operations

- [ByteLengthQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy)
  - : Provides a built-in byte length queuing strategy that can be used when constructing streams.
- [CountQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy)
  - : Provides a built-in chunk counting queuing strategy that can be used when constructing streams.

### Extensions to other APIs

- [Request](Web-API-Request--770242b0f7.md)
  - : When a new `Request` object is constructed, you can pass it a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) in the `body` property of its `RequestInit` dictionary. This `Request` could then be passed to a [fetch()](Web-API-Window-fetch--920006feb5.md) to commence fetching the stream.
- [Response.body](Web-API-Response-body--a1c3317f9c.md)
  - : The response body returned by a successful [fetch request](Web-API-Window-fetch--920006feb5.md) is exposed by default as a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md), and can have a reader attached to it, etc.

### ByteStream-related interfaces

- [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md)
  - : Represents a BYOB ("bring your own buffer") reader that can be used to read stream data supplied by the developer (e.g., a custom [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md) constructor).
- [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md)
  - : Represents a controller allowing control of a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)'s state and internal queue. Byte stream controllers are for byte streams.
- [ReadableStreamBYOBRequest](Web-API-ReadableStreamBYOBRequest--11e6ef88f3.md)
  - : Represents a pull into request in a [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md).

## Examples

We have created a directory of examples to go along with the Streams API documentation — see [mdn/dom-examples/streams](https://github.com/mdn/dom-examples/tree/main/streams). The examples are as follows:

- [Simple stream pump](https://mdn.github.io/dom-examples/streams/simple-pump/): This example shows how to consume a ReadableStream and pass its data to another.
- [Grayscale a PNG](https://mdn.github.io/dom-examples/streams/grayscale-png/): This example shows how a ReadableStream of a PNG can be turned into grayscale.
- [Simple random stream](https://mdn.github.io/dom-examples/streams/simple-random-stream/): This example shows how to use a custom stream to generate random strings, enqueue them as chunks, and then read them back out again.
- [Simple tee example](https://mdn.github.io/dom-examples/streams/simple-tee-example/): This example extends the Simple random stream example, showing how a stream can be teed and both resulting streams can be read independently.
- [Simple writer](https://mdn.github.io/dom-examples/streams/simple-writer/): This example shows how to write to a writable stream, then decode the stream and write the contents to the UI.
- [Unpack chunks of a PNG](https://mdn.github.io/dom-examples/streams/png-transform-stream/): This example shows how [`pipeThrough()`](Web-API-ReadableStream-pipeThrough--9a7947e485.md) can be used to transform a ReadableStream into a stream of other data types by transforming a data of a PNG file into a stream of PNG chunks.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API)

## See also

- [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md)
- [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
- [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
- [Using writable streams](Web-API-Streams_API-Using_writable_streams--32855896d6.md)
