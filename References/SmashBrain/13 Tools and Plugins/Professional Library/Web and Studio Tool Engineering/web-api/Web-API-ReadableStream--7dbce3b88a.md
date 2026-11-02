---
title: MDN — ReadableStream
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66be7992ed98ed32264501d8cc1c2c97c5edbd6df7b6cbe7198a61c515767ac8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 619
---

# MDN — ReadableStream

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [ReadableStream: cancel() method](Web-API-ReadableStream-cancel--bd474c5ebc.md) · [ReadableStream: from() static method](Web-API-ReadableStream-from_static--b5eb10aa08.md) · [ReadableStream: getReader() method](Web-API-ReadableStream-getReader--e576c6161e.md) · [ReadableStream: pipeThrough() method](Web-API-ReadableStream-pipeThrough--9a7947e485.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReadableStream`

## Reference text

*[worker availability: see upstream page]*

The `ReadableStream` interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) represents a readable stream of byte data. The [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) offers a concrete instance of a `ReadableStream` through the [body](Web-API-Response-body--a1c3317f9c.md) property of a [Response](Web-API-Response--3be930f95e.md) object.

`ReadableStream` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

## Constructor

- [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md)
  - : Creates and returns a readable stream object from the given handlers.

## Instance properties

- [ReadableStream.locked](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/locked) *[read-only]*
  - : Returns a boolean indicating whether or not the readable stream is locked to a reader.

## Static methods

- [ReadableStream.from()](Web-API-ReadableStream-from_static--b5eb10aa08.md)
  - : Returns `ReadableStream` from a provided iterable or async iterable object, such as an array, a set, an async generator, and so on.

## Instance methods

- [ReadableStream.cancel()](Web-API-ReadableStream-cancel--bd474c5ebc.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the stream is canceled. Calling this method signals a loss of interest in the stream by a consumer. The supplied `reason` argument will be given to the underlying source, which may or may not use it.
- [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md)
  - : Creates a reader and locks the stream to it. While the stream is locked, no other reader can be acquired until this one is released.
- [ReadableStream.pipeThrough()](Web-API-ReadableStream-pipeThrough--9a7947e485.md)
  - : Provides a chainable way of piping the current stream through a transform stream or any other writable/readable pair.
- [ReadableStream.pipeTo()](Web-API-ReadableStream-pipeTo--9988fbe21e.md)
  - : Pipes the current ReadableStream to a given [WritableStream](Web-API-WritableStream--fdacad6a88.md) and returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that fulfills when the piping process completes successfully, or rejects if any errors were encountered.
- [ReadableStream.tee()](Web-API-ReadableStream-tee--3da9cf3306.md)
  - : The `tee` method [tees](https://streams.spec.whatwg.org/#tee-a-readable-stream) this readable stream, returning a two-element array containing the two resulting branches as new `ReadableStream` instances. Each of those streams receives the same incoming data.

## Async iteration

`ReadableStream` implements the [async iterable protocol](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).
This enables asynchronous iteration over the chunks in a stream using the [`for await...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md) syntax:

```js
const stream = new ReadableStream(getSomeSource());

for await (const chunk of stream) {
  // Do something with each 'chunk'
}
```

The async iterator consumes the stream until it runs out of data or otherwise terminates.
The loop can also exit early due to a `break`, `throw`, or `return` statement.

While iterating, the stream is locked to prevent other consumers from acquiring a reader (attempting to iterate over a stream that is already locked will throw a `TypeError`).
This lock is released when the loop exits.

By default, exiting the loop will also cancel the stream, so that it can no longer be used.
To continue to use a stream after exiting the loop, pass `{ preventCancel: true }` to the stream's `values()` method:

```js
for await (const chunk of stream.values({ preventCancel: true })) {
  // Do something with 'chunk'
  break;
}
// Acquire a reader for the stream and continue reading ...
```

## Examples

### Fetch stream

In the following example, an artificial [Response](Web-API-Response--3be930f95e.md) is created to stream HTML fragments fetched from another resource to the browser.

It demonstrates the usage of a `ReadableStream` in combination with a [Uint8Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Uint8Array--6959d0332a.md).

```js
fetch("https://www.example.org")
  .then((response) => response.body)
  .then((rb) => {
    const reader = rb.getReader();

    return new ReadableStream({
      start(controller) {
        // The following function handles each data chunk
        function push() {
          // "done" is a Boolean and value a "Uint8Array"
          reader.read().then(({ done, value }) => {
            // If there is no more data to read
            if (done) {
              console.log("done", done);
              controller.close();
              return;
            }
            // Get the data and send it to the browser via the controller
            controller.enqueue(value);
            // Check chunks by logging to the console
            console.log(done, value);
            push();
          });
        }

        push();
      },
    });
  })
  .then((stream) =>
    // Respond with our stream
    new Response(stream, { headers: { "Content-Type": "text/html" } }).text(),
  )
  .then((result) => {
    // Do things with result
    console.log(result);
  });
```

### Convert an iterator or async iterator to a stream

The [from()](Web-API-ReadableStream-from_static--b5eb10aa08.md) static method can convert an iterator, such as an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) or [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), or an [(async) iterator](../web-javascript/Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) to a readable stream:

```js
const myReadableStream = ReadableStream.from(iteratorOrAsyncIterator);
```

On browsers that don't support the `from()` method you can instead create your own [custom readable stream](Web-API-Streams_API-Using_readable_streams--df4d53a503.md) to achieve the same result:

```js
function iteratorToStream(iterator) {
  return new ReadableStream({
    async pull(controller) {
      const { value, done } = await iterator.next();

      if (value) {
        controller.enqueue(value);
      }
      if (done) {
        controller.close();
      }
    },
  });
}
```

> [!WARNING]
> This example assumes that the return value (`value` when `done` is `true`), if present, is also a chunk to be enqueued. Some iterator APIs may use the return value for different purposes. You may need to adjust the code based on the API you are interacting with.

### Async iteration of a stream using for await...of

This example shows how you can process the `fetch()` response using a [`for await...of`](../web-javascript/Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md) loop to iterate through the arriving chunks.

```js
const response = await fetch("https://www.example.org");
let total = 0;

// Iterate response.body (a ReadableStream) asynchronously
for await (const chunk of response.body) {
  // Do something with each chunk
  // Here we just accumulate the size of the response.
  total += chunk.length;
}

// Do something with the total
console.log(total);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream)

## See also

- [Streams API concepts](Web-API-Streams_API--78e05f2d60.md)
- [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
- [Using readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
- [Web-streams-polyfill](https://github.com/MattiasBuelens/web-streams-polyfill)
