---
title: MDN — Streams API concepts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Concepts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9ac532408fa550fbffd0cfb7adf1050f1a14ad4b1c6722ae0bf3687fa67d8f00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1537
---

# MDN — Streams API concepts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [ReadableStream: pipeThrough() method](Web-API-ReadableStream-pipeThrough--9a7947e485.md) · [ReadableStream: pipeTo() method](Web-API-ReadableStream-pipeTo--9988fbe21e.md) · [ReadableStream: tee() method](Web-API-ReadableStream-tee--3da9cf3306.md) · [Response: body property](Web-API-Response-body--a1c3317f9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Concepts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/streams_api/concepts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/streams_api/concepts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Streams](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Concepts)

The [Streams API](Web-API-Streams_API--78e05f2d60.md) adds a very useful set of tools to the web platform, providing objects that allow JavaScript to programmatically access streams of data received over the network and process them as desired by the developer. Some of the concepts and terminology associated with streams might be new to you — this article explains all you need to know.

## Readable streams

A readable stream is a data source represented in JavaScript by a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) object that flows from an **underlying source** — this is a resource somewhere on the network or elsewhere on your domain that you want to get data from.

There are two types of underlying sources:

- **Push sources** constantly push data at you when you've accessed them, and it is up to you to start, pause, or cancel access to the stream. Examples include video streams and TCP/[Web sockets](Web-API-WebSockets_API--04504fba31.md).
- **Pull sources** require you to explicitly request data from them once connected to. Examples include a file access operation via a [fetch()](Web-API-Window-fetch--920006feb5.md) request.

### Chunks

The data is read sequentially in small pieces called **chunks**. A chunk can be a single byte, or it can be something larger such as a [typed array](../web-javascript/Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) of a certain size. A single stream can contain chunks of different sizes and types.

[Source image: Readable streams data flow](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Concepts/readable_streams.png)

The chunks placed in a stream are said to be **enqueued** — this means they are waiting in a queue ready to be read. An **internal queue** keeps track of the chunks that have not yet been read (see the Internal queues and queuing strategies section below).

### Readers, consumers, and controllers

The chunks inside the stream are read by a **reader** — this processes the data one chunk at a time, allowing you to do whatever kind of operation you want to do on it. The reader plus the other processing code that goes along with it is called a **consumer**.

There is also a construct you'll use called a **controller** — each reader has an associated controller that allows you to control the stream (for example, to close it if wished).

### Locking

Only one reader can read a stream at a time; when a reader is created and starts reading a stream (an **active reader**), we say it is **locked** to it. If you want another reader to start reading your stream, you typically need to cancel the first reader before you do anything else (although you can **tee** streams, see the Teeing section below)

### Readable streams and byte streams

Note that there are two different types of readable stream. As well as the conventional readable stream there is a type called a byte stream — this is an extended version of a conventional stream for reading underlying byte sources. Compared with the conventional readable stream, byte streams are allowed to be read by BYOB readers (BYOB, "bring your own buffer"). This kind of reader allows streams to be read straight into a buffer supplied by the developer, minimizing the copying required. Which underlying stream (and by extension, reader and controller) your code will use depends on how the stream was created in the first place (see the [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md) constructor page).

You can make use of ready-made readable streams via mechanisms like a [Response.body](Web-API-Response-body--a1c3317f9c.md) from a fetch request, or roll your own streams using the [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md) constructor.

## Teeing

Even though only a single reader can read a stream at once, it is possible to split a stream into two identical copies, which can then be read by two separate readers. This is called **teeing**.

In JavaScript, this is achieved via the [ReadableStream.tee()](Web-API-ReadableStream-tee--3da9cf3306.md) method — it outputs an array containing two identical copies of the original readable stream, which can then be read independently by two separate readers.

You might do this for example in a [ServiceWorker](Web-API-Service_Worker_API--dd1581f80f.md) if you want to fetch a response from the server and stream it to the browser, but also stream it to the ServiceWorker cache. Since a response body cannot be consumed more than once, and a stream can't be read by more than one reader at once, you'd need two copies to do this.

[Source image: Teeing data flow](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Concepts/tee.png)

## Writable streams

A **writable stream** is a destination into which you can write data, represented in JavaScript by a [WritableStream](Web-API-WritableStream--fdacad6a88.md) object. This serves as an abstraction over the top of an **underlying sink** — a lower-level I/O sink into which raw data is written.

The data is written to the stream via a **writer**, one chunk at a time. A chunk can take a multitude of forms, just like the chunks in a reader. You can use whatever code you like to produce the chunks ready for writing; the writer plus the associated code is called a **producer**.

When a writer is created and starts writing to a stream (an **active writer**), it is said to be **locked** to it. Only one writer can write to a writable stream at one time. If you want another writer to start writing to your stream, you typically need to abort it before you then attach another writer to it.

An **internal queue** keeps track of the chunks that have been written to the stream but not yet been processed by the underlying sink.

There is also a construct you'll use called a controller — each writer has an associated controller that allows you to control the stream (for example, to abort it if wished).

[Source image: Writable streams data flow](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Concepts/writable_streams.png)

You can make use of writable streams using the [WritableStream()](Web-API-WritableStream-WritableStream--2e0b6a1009.md) constructor. These currently have very limited availability in browsers.

## Pipe chains

The Streams API makes it possible to pipe streams into one another using a structure called a **pipe chain**.
There are two methods that facilitate this:

- [ReadableStream.pipeThrough()](Web-API-ReadableStream-pipeThrough--9a7947e485.md) — pipes the stream through a **transform stream**, potentially transforming the data format along the way.
  This might be used, for example, to encode or decode video frames, compress or decompress data, or otherwise convert data from one form to another.

  A transform stream consists of a pair of streams: a readable stream from which data is read and a writable stream into which it is written, along with appropriate mechanisms to ensure that new data is made available to read as soon as data is written.

  [TransformStream](Web-API-TransformStream--11290d7e0d.md) is a concrete implementation of a transform stream, but any object that has the same readable stream and writable stream properties can be passed to `pipeThrough()`.

- [ReadableStream.pipeTo()](Web-API-ReadableStream-pipeTo--9988fbe21e.md) — pipes to a writable stream that acts as the end point of the pipe chain.

The start of the pipe chain is called the **original source**, and the end is called the **ultimate sink**.

[Source image: pipe chain diagram](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Concepts/pipechain.png)

## Backpressure

An important concept in streams is **backpressure** — this is the process by which a single stream or a pipe chain regulates the speed of reading/writing. When a stream later in the chain is still busy and isn't yet ready to accept more chunks, it sends a signal backwards through the chain to tell earlier transform streams (or the original source) to slow down delivery so that you don't end up with a bottleneck anywhere.

To use backpressure in a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md), we can ask the controller for the chunk size desired by the consumer by querying the [ReadableStreamDefaultController.desiredSize](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/desiredSize) property on the controller. If it is too low, our `ReadableStream` can tell its underlying source to stop sending data, and we backpressure along the stream chain.

If later on the consumer again wants to receive data, we can use the pull method in the stream creation to tell our underlying source to feed our stream with data.

## Internal queues and queuing strategies

As mentioned earlier, the chunks in a stream that have not yet been processed and finished with are kept track of by an internal queue.

- In the case of readable streams, these are the chunks that have been enqueued but not yet read
- In the case of writable streams, these are chunks that have been written but not yet processed by the underlying sink.

Internal queues employ a **queuing strategy**, which dictates how to signal backpressure based on the **internal queue state.**

In general, the strategy compares the size of the chunks in the queue to a value called the **high water mark**, which is the largest total chunk size that the queue would prefer to manage.

The calculation performed is

`high water mark - total size of chunks in queue = desired size`

The **desired size** is the number of chunks the stream can still accept to keep the stream flowing but below the high water mark in size.
Chunk generation will be slowed down/sped up as appropriate to keep the stream flowing as fast as possible while keeping the desired size above zero.
If the value falls to zero (or below), it means that chunks are being generated faster than the stream can cope with, which may result in problems.

As an example, let's take a chunk size of 1, and a high water mark of 3.
This means that up to 3 chunks can be enqueued before the high water mark is reached and backpressure is applied.
