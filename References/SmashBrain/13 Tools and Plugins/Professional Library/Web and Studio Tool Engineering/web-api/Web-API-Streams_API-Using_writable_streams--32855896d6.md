---
title: MDN — Using writable streams
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Using_writable_streams
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed764256a7bf55f1e3f28c229af25c2def056982cd57bbc7849fc181451ba1f5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 925
---

# MDN — Using writable streams

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Streams API](Web-API-Streams_API--78e05f2d60.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) · [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md) · [WritableStream: WritableStream() constructor](Web-API-WritableStream-WritableStream--2e0b6a1009.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Using_writable_streams) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/streams_api/using_writable_streams/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/streams_api/using_writable_streams/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Streams](https://developer.mozilla.org/en-US/docs/Web/API/Streams_API/Using_writable_streams)

As a JavaScript developer, programmatically writing data to a stream is very useful! This article explains the [Streams API](Web-API-Streams_API--78e05f2d60.md)'s writable stream functionality.

> [!NOTE]
> This article assumes that you understand the use cases of writable streams, and are aware of the high-level concepts.
> If not, we suggest that you first read the [Streams concepts and usage overview](Web-API-Streams_API--78e05f2d60.md) and dedicated [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) article, then come back.

> [!NOTE]
> If you are looking for information about readable streams, try [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md) and [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) instead.

## Introducing an example

In our [dom-examples/streams](https://github.com/mdn/dom-examples/tree/main/streams) repo you'll find a [Simple writer example](https://github.com/mdn/dom-examples/blob/main/streams/simple-writer/index.html) ([see it live also](https://mdn.github.io/dom-examples/streams/simple-writer/)). This takes a given message and writes it into a writable stream, displaying each chunk on the UI as it is written to the stream and also displaying the whole message on the UI when writing has finished.

## How writable streams work

Let's look at how the writable stream functionality in our demo works.

### Constructing a writable stream

To create a writable stream, we use the [WritableStream()](Web-API-WritableStream-WritableStream--2e0b6a1009.md) constructor; the syntax looks complex at first, but actually isn't too bad.

The syntax skeleton looks like this:

```js
const stream = new WritableStream(
  {
    start(controller) {},
    write(chunk, controller) {},
    close() {},
    abort(reason) {},
  },
  {
    highWaterMark: 3,
    size: () => 1,
  },
);
```

The constructor takes two objects as parameters. The first object is required, and creates a model in JavaScript of the underlying sink the data is being written to. The second object is optional, and allows you to specify a [custom queueing strategy](Web-API-Streams_API-Concepts--1cad36b13f.md) to use for your stream, which takes the form of an instance of [ByteLengthQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy) or [CountQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy).

The first object can contain up to four members, all of which are optional:

1. `start(controller)` — A method that is called once, immediately after the [WritableStream](Web-API-WritableStream--fdacad6a88.md) is constructed. Inside this method, you should include code that sets up the stream functionality, e.g., getting access to the underlying sink.
2. `write(chunk,controller)` — A method that is called repeatedly every time a new chunk is ready to be written to the underlying sink (specified in the `chunk` parameter).
3. `close()` — A method that is called if the app signals that it has finished writing chunks to the stream. It should do whatever is necessary to finalize writes to the underlying sink, and release access to it.
4. `abort(reason)` — A method that will be called if the app signals that it wishes to abruptly close the stream and put it in an errored state.

The constructor call in our example looks like this:

```js
const decoder = new TextDecoder("utf-8");
const queuingStrategy = new CountQueuingStrategy({ highWaterMark: 1 });
let result = "";
const writableStream = new WritableStream(
  {
    // Implement the sink
    write(chunk) {
      return new Promise((resolve, reject) => {
        const buffer = new ArrayBuffer(1);
        const view = new Uint8Array(buffer);
        view[0] = chunk;
        const decoded = decoder.decode(view, { stream: true });
        const listItem = document.createElement("li");
        listItem.textContent = `Chunk decoded: ${decoded}`;
        list.appendChild(listItem);
        result += decoded;
        resolve();
      });
    },
    close() {
      const listItem = document.createElement("li");
      listItem.textContent = `[MESSAGE RECEIVED] ${result}`;
      list.appendChild(listItem);
    },
    abort(err) {
      console.error("Sink error:", err);
    },
  },
  queuingStrategy,
);
```

- The `write()` method contains a promise including code that decodes each written chunk into a format that can be written to the UI. This is called when each chunk is actually written (see the next section).
- The `close()` method is called automatically when writing has finished — it prints the entire decoded result to the UI in one string.
- The `abort()` method prints an error to the console if the stream is aborted.

### Writing

To actually write content to the stream we call the `sendMessage()` function, passing it a message to be written and the stream to write to:

```js
sendMessage("Hello, world.", writableStream);
```

The `sendMessage()` definition looks like so:

```js
function sendMessage(message, writableStream) {
  // defaultWriter is of type WritableStreamDefaultWriter
  const defaultWriter = writableStream.getWriter();
  const encoder = new TextEncoder();
  const encoded = encoder.encode(message);
  encoded.forEach((chunk) => {
    defaultWriter.ready
      .then(() => defaultWriter.write(chunk))
      .then(() => console.log("Chunk written to sink."))
      .catch((err) => console.error("Chunk error:", err));
  });
  // Call ready again to ensure that all chunks are written
  //   before closing the writer.
  defaultWriter.ready
    .then(() => defaultWriter.close())
    .then(() => console.log("All chunks written"))
    .catch((err) => console.error("Stream error:", err));
}
```

So here we create a writer to write the chunks to the stream using [WritableStream.getWriter()](Web-API-WritableStream-getWriter--b7955b8742.md). This creates a [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md) instance.

We also create a new [TextEncoder](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder) instance using the relevant constructor to encode the message into chunks to be put into the stream.

With the chunks encoded, we then call [`forEach()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray-forEach--64e099967b.md) on the resulting array. Inside this block we use [WritableStreamDefaultWriter.ready](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/ready) to check whether the writer is ready to have another chunk written to it. `ready` returns a promise that fulfills when this is the case, inside of which we call [WritableStreamDefaultWriter.write()](Web-API-WritableStreamDefaultWriter-write--18da2cf30c.md) to actually write the chunk to the stream. This also triggers the `write()` method specified inside the `WritableStream()` constructor, as discussed above.

After the chunks have all been written, we then perform the `ready` check once more, to check that the last chunk has finished being written and all the work is done. When this `ready` check fulfills, we invoke [WritableStreamDefaultWriter.close()](Web-API-WritableStreamDefaultWriter-close--8a58853f39.md) to close the stream. This also triggers the `close()` method specified inside the `WritableStream()` constructor, as discussed above.

### Controllers

As you'll have noticed when studying the `WritableStream()` syntax skeleton, the `start()`, `write()`, and `close()` methods can optionally have a `controller` parameter passed to them. This contains an instance of the [WritableStreamDefaultController](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController) interface, which can be used by the developer to further control the stream as required.

This currently only has one method available on it — [WritableStreamDefaultController.error()](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController/error), which when invoked causes future interactions with the stream to error. This is useful when another part of an app goes wrong, and you want to propagate the error to the stream so that the whole system fails cleanly, rather than risking garbage being silently written to the stream (or something similarly bad).

### Closing and aborting

As mentioned above, we call the `close()` method when the writing is finished, which triggers the `close()` method specified inside the `WritableStream()` constructor.

We could also abort the stream by calling [WritableStreamDefaultWriter.abort()](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/abort).

The difference is that when close is called, any previously enqueued chunks are written and finished with before the stream is closed.

When abort is called, any previously enqueued chunks are just thrown away immediately and then the stream is moved to an errored state. This also triggers any `abort()` method specified in the `WritableStream()` constructor to be invoked.
