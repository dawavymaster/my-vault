---
title: MDN — WritableStreamDefaultWriter
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4151c6d8af92a8d469bd2380be6be4640ddad01d8a556b1fa187c8d522dfa1b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — WritableStreamDefaultWriter

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Streams API](Web-API-Streams_API--78e05f2d60.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md) · [WritableStream: getWriter() method](Web-API-WritableStream-getWriter--b7955b8742.md) · [WritableStreamDefaultWriter: WritableStreamDefaultWriter() constructor](Web-API-WritableStreamDefaultWriter-WritableStreamDefaultWriter--2c6342551a.md) · [WritableStreamDefaultWriter: close() method](Web-API-WritableStreamDefaultWriter-close--8a58853f39.md) · [WritableStreamDefaultWriter: write() method](Web-API-WritableStreamDefaultWriter-write--18da2cf30c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/writablestreamdefaultwriter/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/writablestreamdefaultwriter/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WritableStreamDefaultWriter`

## Reference text

*[worker availability: see upstream page]*

The **`WritableStreamDefaultWriter`** interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) is the object returned by [WritableStream.getWriter()](Web-API-WritableStream-getWriter--b7955b8742.md) and once created locks the writer to the `WritableStream` ensuring that no other streams can write to the underlying sink.

## Constructor

- [WritableStreamDefaultWriter()](Web-API-WritableStreamDefaultWriter-WritableStreamDefaultWriter--2c6342551a.md)
  - : Creates a new `WritableStreamDefaultWriter` object instance.

## Instance properties

- [WritableStreamDefaultWriter.closed](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/closed) *[read-only]*
  - : Allows you to write code that responds to an end to the streaming process. Returns a promise that fulfills if the stream becomes closed, or rejects if the stream errors or the writer's lock is released.
- [WritableStreamDefaultWriter.desiredSize](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/desiredSize) *[read-only]*
  - : Returns the desired size required to fill the stream's internal queue.
- [WritableStreamDefaultWriter.ready](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/ready) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the desired size of the stream's internal queue transitions from non-positive to positive, signaling that it is no longer applying backpressure.

## Instance methods

- [WritableStreamDefaultWriter.abort()](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/abort)
  - : Aborts the stream, signaling that the producer can no longer successfully write to the stream and it is to be immediately moved to an error state, with any queued writes discarded.
- [WritableStreamDefaultWriter.close()](Web-API-WritableStreamDefaultWriter-close--8a58853f39.md)
  - : Closes the associated writable stream.
- [WritableStreamDefaultWriter.releaseLock()](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/releaseLock)
  - : Releases the writer's lock on the corresponding stream. After the lock is released, the writer is no longer active. If the associated stream is errored when the lock is released, the writer will appear errored in the same way from now on; otherwise, the writer will appear closed.
- [WritableStreamDefaultWriter.write()](Web-API-WritableStreamDefaultWriter-write--18da2cf30c.md)
  - : Writes a passed chunk of data to a [WritableStream](Web-API-WritableStream--fdacad6a88.md) and its underlying sink, then returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to indicate the success or failure of the write operation.

## Examples

The following example shows the creation of a `WritableStream` with a custom sink and an API-supplied queuing strategy. It then calls a function called `sendMessage()`, passing the newly created stream and a string. Inside this function it calls the stream's `getWriter()` method, which returns an instance of `WritableStreamDefaultWriter`. A `forEach()` call is used to write each chunk of the string to the stream. Finally, `write()` and `close()` return promises that are processed to deal with success or failure of chunks and streams.

```js
const list = document.querySelector("ul");

async function sendMessage(message, writableStream) {
  // defaultWriter is of type WritableStreamDefaultWriter
  const defaultWriter = writableStream.getWriter();
  const encoder = new TextEncoder();
  const encoded = encoder.encode(message);

  try {
    for (const chunk of encoded) {
      await defaultWriter.ready;
      await defaultWriter.write(chunk);
      console.log("Chunk written to sink.");
    }
    // Call ready again to ensure that all chunks are written
    // before closing the writer.
    await defaultWriter.ready;
    await defaultWriter.close();
    console.log("All chunks written");
  } catch (err) {
    console.log("Error:", err);
  }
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

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter)
