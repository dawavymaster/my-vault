---
title: 'MDN — ReadableStream: ReadableStream() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/ReadableStream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 24f74fafd953f40a167ff662f265171a63cb8c18faf547ffbc9ea73bb7e0acf7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 725
---

# MDN — ReadableStream: ReadableStream() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableByteStreamController: byobRequest property](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: cancel() method](Web-API-ReadableStream-cancel--bd474c5ebc.md) · [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md) · [ReadableStreamDefaultController: close() method](Web-API-ReadableStreamDefaultController-close--89f600186f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/ReadableStream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/readablestream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/readablestream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.ReadableStream.ReadableStream`

## Reference text

*[worker availability: see upstream page]*

The **`ReadableStream()`** constructor creates and returns a readable stream object from the given handlers.

Note that while all parameters are technically optional, omitting the `underlyingSource` will result in a stream that has no source, and that can't be read from (readers return a promise that will never be resolved).

## Syntax

```js-nolint
new ReadableStream()
new ReadableStream(underlyingSource)
new ReadableStream(underlyingSource, queuingStrategy)
```

### Parameters

- `underlyingSource` *[optional]*
  - : An object containing methods and properties that define how the constructed stream instance will behave.
    `underlyingSource` can contain the following:
    - `start` (controller) *[optional]*
      - : This is a method, called immediately when the object is constructed. The
        contents of this method are defined by the developer, and should aim to get access
        to the stream source, and do anything else required to set up the stream
        functionality. If this process is to be done asynchronously, it can return a
        promise to signal success or failure. The `controller` parameter passed
        to this method is a [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md) or a
        [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md), depending on the value of the
        `type` property. This can be used by the developer to control the
        stream during set up.
    - `pull` (controller) *[optional]*
      - : This method, also defined by the developer, will be called repeatedly when the
        stream's internal queue of chunks is not full, up until it reaches its high water
        mark. If `pull()` returns a promise, then it won't be called again
        until that promise fulfills; if the promise rejects, the stream will become
        errored. The `controller` parameter passed to this method is a
        [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md) or a
        [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md), depending on the value of the
        `type` property. This can be used by the developer to control the
        stream as more chunks are fetched. This function will not be called until `start()`
        successfully completes. Additionally, it will only be called repeatedly if it
        enqueues at least one chunk or fulfills a BYOB request; a no-op `pull()`
        implementation will not be continually called.
    - `cancel` (reason) *[optional]*
      - : This method, also defined by the developer, will be called if the app signals
        that the stream is to be canceled (e.g., if [ReadableStream.cancel()](Web-API-ReadableStream-cancel--bd474c5ebc.md)
        is called). The contents should do whatever is necessary to release access to the
        stream source. If this process is asynchronous, it can return a promise to signal
        success or failure. The `reason` parameter contains a
        string describing why the stream was canceled.
    - `type` *[optional]*
      - : This property controls what type of readable stream is being dealt with. If it
        is included with a value set to `"bytes"`, the passed controller object
        will be a [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) capable of handling a BYOB
        (bring your own buffer)/byte stream. If it is not included, the passed controller
        will be a [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md).
    - `autoAllocateChunkSize` *[optional]*
      - : For byte streams, the developer can set the `autoAllocateChunkSize` with a positive integer value to turn on the stream's auto-allocation feature.
        With this is set, the stream implementation will automatically allocate a view buffer of the specified size in [ReadableByteStreamController.byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) when required.

        This must be set to enable zero-copy transfers to be used with a default [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md).
        If not set, a default reader will still stream data, but [ReadableByteStreamController.byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) will always be `null` and transfers to the consumer must be via the stream's internal queues.

- `queuingStrategy` *[optional]*
  - : An object that optionally defines a queuing strategy for the stream. This takes two
    parameters:
    - `highWaterMark`
      - : A non-negative integer — this defines the total size of all chunks that can be
        contained in the internal queue before backpressure is applied.
    - `size(chunk)`
      - : A method containing a parameter `chunk` — this indicates the size to
        use for each chunk, in bytes.

    > [!NOTE]
    > You could define your own custom
    > `queuingStrategy`, or use an instance of
    > [ByteLengthQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/ByteLengthQueuingStrategy) or [CountQueuingStrategy](https://developer.mozilla.org/en-US/docs/Web/API/CountQueuingStrategy)
    > for this object value. If no `queuingStrategy` is supplied, the default
    > used is the same as a `CountQueuingStrategy` with a high water mark of
    > 1\.

### Return value

An instance of the [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) object.

### Exceptions

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if the supplied type value is neither `"bytes"` nor `undefined`.

## Examples

In the following simple example, a custom `ReadableStream` is created using
a constructor (see our [Simple random stream example](https://mdn.github.io/dom-examples/streams/simple-random-stream/) for the full code). The `start()` function generates a
random string of text every second and enqueues it into the stream. A
`cancel()` function is also provided to stop the generation if
[ReadableStream.cancel()](Web-API-ReadableStream-cancel--bd474c5ebc.md) is called for any reason.

When a button is pressed, the generation is stopped, the stream is closed using
[ReadableStreamDefaultController.close()](Web-API-ReadableStreamDefaultController-close--89f600186f.md), and another function is run,
which reads the data back out of the stream.

```js
let interval;
const stream = new ReadableStream({
  start(controller) {
    interval = setInterval(() => {
      let string = randomChars();

      // Add the string to the stream
      controller.enqueue(string);

      // show it on the screen
      let listItem = document.createElement("li");
      listItem.textContent = string;
      list1.appendChild(listItem);
    }, 1000);

    button.addEventListener("click", () => {
      clearInterval(interval);
      fetchStream();
      controller.close();
    });
  },
  pull(controller) {
    // We don't really need a pull in this example
  },
  cancel() {
    // This is called if the reader cancels,
    // so we should stop generating strings
    clearInterval(interval);
  },
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/ReadableStream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/ReadableStream)

## See also

- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
- [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md)
- [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md)
- [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
