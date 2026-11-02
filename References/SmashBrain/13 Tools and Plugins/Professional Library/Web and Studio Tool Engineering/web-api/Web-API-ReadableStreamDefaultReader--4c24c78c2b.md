---
title: MDN — ReadableStreamDefaultReader
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 82dbe73fffe4e5ed1a1d97e0094ed184cd1f6cb759a65545d985520b4078674b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 311
---

# MDN — ReadableStreamDefaultReader

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) · [ReadableStreamDefaultReader: cancel() method](Web-API-ReadableStreamDefaultReader-cancel--4706b39fcf.md) · [ReadableStreamDefaultReader: read() method](Web-API-ReadableStreamDefaultReader-read--3d3dd8da97.md) · [Response](Web-API-Response--3be930f95e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreamdefaultreader/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreamdefaultreader/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReadableStreamDefaultReader`

## Reference text

*[worker availability: see upstream page]*

The **`ReadableStreamDefaultReader`** interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) represents a default reader that can be used to read stream data supplied from a network (such as a fetch request).

A `ReadableStreamDefaultReader` can be used to read from a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) that has an underlying source of any type (unlike a [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md), which can only be used with readable streams that have an _underlying byte source_).

Note however that zero-copy transfer from an underlying source is only supported for underlying byte sources that autoallocate buffers.
In other words, the stream must have been [constructed](Web-API-ReadableStream-ReadableStream--98b96e3376.md) specifying both [`type="bytes"`](Web-API-ReadableStream-ReadableStream--98b96e3376.md) and [`autoAllocateChunkSize`](Web-API-ReadableStream-ReadableStream--98b96e3376.md).
For any other underlying source, the stream will always satisfy read requests with data from internal queues.

## Constructor

- [ReadableStreamDefaultReader()](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/ReadableStreamDefaultReader)
  - : Creates and returns a `ReadableStreamDefaultReader` object instance.

## Instance properties

- [ReadableStreamDefaultReader.closed](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/closed) *[read-only]*
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills when the stream closes, or rejects if the stream throws an error or the reader's lock is released. This property enables you to write code that responds to an end to the streaming process.

## Instance methods

- [ReadableStreamDefaultReader.cancel()](Web-API-ReadableStreamDefaultReader-cancel--4706b39fcf.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the stream is canceled. Calling this method signals a loss of interest in the stream by a consumer. The supplied `reason` argument will be given to the underlying source, which may or may not use it.
- [ReadableStreamDefaultReader.read()](Web-API-ReadableStreamDefaultReader-read--3d3dd8da97.md)
  - : Returns a promise providing access to the next chunk in the stream's internal queue.
- [ReadableStreamDefaultReader.releaseLock()](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader/releaseLock)
  - : Releases the reader's lock on the stream.

## Examples

In the following example, an artificial [Response](Web-API-Response--3be930f95e.md) is created to stream HTML fragments fetched from another resource to the browser.

It demonstrates the usage of a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) in combination with a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md).

```js
fetch("https://www.example.org/").then((response) => {
  const reader = response.body.getReader();
  const stream = new ReadableStream({
    start(controller) {
      // The following function handles each data chunk
      function push() {
        // "done" is a Boolean and value a "Uint8Array"
        return reader.read().then(({ done, value }) => {
          // Is there no more data to read?
          if (done) {
            // Tell the browser that we have finished sending data
            controller.close();
            return;
          }

          // Get the data and send it to the browser via the controller
          controller.enqueue(value);
          push();
        });
      }

      push();
    },
  });

  return new Response(stream, { headers: { "Content-Type": "text/html" } });
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultReader)

## See also

- [Streams API concepts](Web-API-Streams_API--78e05f2d60.md)
- [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
