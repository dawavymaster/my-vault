---
title: 'MDN — ReadableStreamDefaultController: enqueue() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/enqueue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 99ee1a9736209699763990a9b644857c1f50c5fa37dca4f7b3e00d886dcbd624
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 183
---

# MDN — ReadableStreamDefaultController: enqueue() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream: cancel() method](Web-API-ReadableStream-cancel--bd474c5ebc.md) · [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md) · [ReadableStreamDefaultController: close() method](Web-API-ReadableStreamDefaultController-close--89f600186f.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md) · [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/enqueue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreamdefaultcontroller/enqueue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreamdefaultcontroller/enqueue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ReadableStreamDefaultController.enqueue`

## Reference text

*[worker availability: see upstream page]*

The **`enqueue()`** method of the
[ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md) interface enqueues a given [chunk](Web-API-Streams_API-Concepts--1cad36b13f.md) in the associated stream.

## Syntax

```js-nolint
enqueue(chunk)
```

### Parameters

- `chunk`
  - : The chunk to enqueue.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `enqueue()` is called when the stream is not readable — because it is already closed, canceled, or errored — or because it has been requested to close by the underlying source but it has not yet done so because there are still enqueued chunks to read.

## Examples

In the following simple example, a custom `ReadableStream` is created using
a constructor (see our [Simple random stream example](https://mdn.github.io/dom-examples/streams/simple-random-stream/) for the full code). The `start()` function generates a
random string of text every second and enqueues it into the stream — see
`controller.enqueue(string)`. A `cancel()` function is also
provided to stop the generation if [ReadableStream.cancel()](Web-API-ReadableStream-cancel--bd474c5ebc.md) is called for
any reason.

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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/enqueue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamDefaultController/enqueue)

## See also

- [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
- [ReadableStreamDefaultController](Web-API-ReadableStreamDefaultController--1437b38dd3.md)
