---
title: MDN — ReadableStreamDefaultController
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a32a6ad1a4212f70332be04ed05f96b18e12163c456bcba0a74f3914bb363ef9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — ReadableStreamDefaultController

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: cancel() method](Web-API-ReadableStream-cancel--bd474c5ebc.md) · [ReadableStreamDefaultController: close() method](Web-API-ReadableStreamDefaultController-close--89f600186f.md) · [ReadableStreamDefaultController: enqueue() method](Web-API-ReadableStreamDefaultController-enqueue--1f6fa17060.md) · [Streams API](Web-API-Streams_API--78e05f2d60.md) · [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreamdefaultcontroller/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreamdefaultcontroller/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReadableStreamDefaultController`

## Reference text

*[worker availability: see upstream page]*

The **`ReadableStreamDefaultController`** interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) represents a controller allowing control of a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)'s state and internal queue. Default controllers are for streams that are not byte streams.

## Constructor

None. `ReadableStreamDefaultController` instances are created automatically during `ReadableStream` construction.

## Instance properties

- [ReadableStreamDefaultController.desiredSize](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/desiredSize) *[read-only]*
  - : Returns the desired size required to fill the stream's internal queue.

## Instance methods

- [ReadableStreamDefaultController.close()](Web-API-ReadableStreamDefaultController-close--89f600186f.md)
  - : Closes the associated stream.
- [ReadableStreamDefaultController.enqueue()](Web-API-ReadableStreamDefaultController-enqueue--1f6fa17060.md)
  - : Enqueues a given chunk in the associated stream.
- [ReadableStreamDefaultController.error()](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/error)
  - : Causes any future interactions with the associated stream to error.

## Examples

In the following simple example, a custom `ReadableStream` is created using a constructor (see our [Simple random stream example](https://mdn.github.io/dom-examples/streams/simple-random-stream/) for the full code). The `start()` function generates a random string of text every second and enqueues it into the stream. A `cancel()` function is also provided to stop the generation if [ReadableStream.cancel()](Web-API-ReadableStream-cancel--bd474c5ebc.md) is called for any reason.

Note that a `ReadableStreamDefaultController` object is provided as the parameter of the `start()` and `pull()` functions.

When a button is pressed, the generation is stopped, the stream is closed using [ReadableStreamDefaultController.close()](Web-API-ReadableStreamDefaultController-close--89f600186f.md), and another function is run, which reads the data back out of the stream.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController)

## See also

- [Streams API concepts](Web-API-Streams_API--78e05f2d60.md)
- [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
