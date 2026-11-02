---
title: 'MDN — WritableStream: WritableStream() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/WritableStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 33e403f40197f5e3f6325eef50b062f8e149c18e7e0adfaa7e3c5894f2c00e99
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 700
---

# MDN — WritableStream: WritableStream() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md) · [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/WritableStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/writablestream/writablestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/writablestream/writablestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.WritableStream.WritableStream`

## Reference text

*[worker availability: see upstream page]*

The **`WritableStream()`** constructor creates a new [WritableStream](Web-API-WritableStream--fdacad6a88.md) object instance.

## Syntax

```js-nolint
new WritableStream(underlyingSink)
new WritableStream(underlyingSink, queuingStrategy)
```

### Parameters

- `underlyingSink` *[optional]*
  - : An object containing methods and properties that define how the constructed stream instance will behave.
    The `controller` parameter passed to this object's `start()` and `write()` methods is a [WritableStreamDefaultController](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultController) that provides abort and error signaling.
    `underlyingSink` can contain the following:
    - `start(controller)` *[optional]*
      - : This is a method, called immediately when the object is constructed.
        The contents of this method are defined by the developer, and should aim to get access to the underlying sink. If this process is to be done asynchronously, it can return a promise to signal success or failure.
    - `write(chunk, controller)` *[optional]*
      - : This method, also defined by the developer, will be called when a new chunk of data (specified in the `chunk` parameter) is ready to be written to the underlying sink.
        It can return a promise to signal success or failure of the write operation.
        This method will be called only after previous writes have succeeded, and never after the stream is closed or aborted (see below).
    - `close()` *[optional]*
      - : This method, also defined by the developer, will be called if the app signals that it has finished writing chunks to the stream.
        The contents should do whatever is necessary to finalize writes to the underlying sink, and release access to it.
        If this process is asynchronous, it can return a promise to signal success or failure.
        This method will be called only after all queued-up writes have succeeded.
    - `abort(reason)` *[optional]*
      - : This method, also defined by the developer, will be called if the app signals that it wishes to abruptly close the stream and put it in an errored state.
        It can clean up any held resources, much like `close()`, but `abort()` will be called even if writes are queued up — those chunks will be thrown away.
        If this process is asynchronous, it can return a promise to signal success or failure.
        The `reason` parameter contains a string describing why the stream was aborted.

- `queuingStrategy` *[optional]*
  - : An object that optionally defines a queuing strategy for the stream.
    This takes two parameters:
    - `highWaterMark`
      - : A non-negative integer — this defines the total number of chunks that can be contained in the internal queue before backpressure is applied.
    - `size(chunk)`
      - : A method containing a parameter `chunk` — this indicates the size to use for each chunk, in bytes.

    > [!NOTE]
    > You could define your own custom `queuingStrategy`, or use an instance of [ByteLengthQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy) or [CountQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy) for this object value.
    > If no `queuingStrategy` is supplied, the default used is the same as a `CountQueuingStrategy` with a high water mark of 1\.

### Return value

An instance of the [WritableStream](Web-API-WritableStream--fdacad6a88.md) object.

## Examples

The following example illustrates several features of this interface.
It shows the creation of the `WritableStream` with a custom sink and an API-supplied queuing strategy. It then calls a function called `sendMessage()`, passing the newly created stream and a string.
Inside this function it calls the stream's `getWriter()` method, which returns an instance of [WritableStreamDefaultWriter](Web-API-WritableStreamDefaultWriter--76210f6b40.md).
A `forEach()` call is used to write each chunk of the string to the stream. Finally, `write()` and `close()` return promises that are processed to deal with success or failure of chunks and streams.

```js
const list = document.querySelector("ul");

function sendMessage(message, writableStream) {
  // defaultWriter is of type WritableStreamDefaultWriter
  const defaultWriter = writableStream.getWriter();
  const encoder = new TextEncoder();
  const encoded = encoder.encode(message);
  encoded.forEach((chunk) => {
    defaultWriter.ready
      .then(() => defaultWriter.write(chunk))
      .then(() => {
        console.log("Chunk written to sink.");
      })
      .catch((err) => {
        console.log("Chunk error:", err);
      });
  });
  // Call ready again to ensure that all chunks are written
  //   before closing the writer.
  defaultWriter.ready
    .then(() => {
      defaultWriter.close();
    })
    .then(() => {
      console.log("All chunks written");
    })
    .catch((err) => {
      console.log("Stream error:", err);
    });
}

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
      console.log("Sink error:", err);
    },
  },
  queuingStrategy,
);

sendMessage("Hello, world.", writableStream);
```

You can find the full code in our [Simple writer example](https://mdn.github.io/dom-examples/streams/simple-writer/).

### Backpressure

Because of how backpressure is supported in the API, its implementation in code may be less than obvious.
To see how backpressure is implemented look for three things.

- The `highWaterMark` property, which is set when creating the counting strategy using `new CountQueuingStrategy`, sets the maximum amount of data that the `WritableStream` instance will handle in a single `write()` operation.
  In this example, it's the maximum amount of data that can be sent to `defaultWriter.write()`, in the `sendMessage` function.
- The `defaultWriter.ready` property returns a promise that resolves when the sink (the first property of the `WritableStream` constructor) is done writing data.
  The data source can either write more data using `defaultWriter.write()` or call `defaultWriter.close()`, as demonstrated in the example above.
  Calling `close()` too early can prevent data from being written.
  This is why the example calls `defaultWriter.ready` twice.
- The [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) returned by the sink's `write()` method tells the `WritableStream` and its writer when to resolve `defaultWriter.ready`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/WritableStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WritableStream/WritableStream)
