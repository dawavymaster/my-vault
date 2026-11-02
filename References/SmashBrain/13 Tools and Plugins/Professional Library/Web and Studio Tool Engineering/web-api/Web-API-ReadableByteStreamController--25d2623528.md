---
title: MDN — ReadableByteStreamController
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b347f9f9845fac6b7c16bff7d3627c63e8cf597310a469ea469b23b6999414fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 647
---

# MDN — ReadableByteStreamController

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController: byobRequest property](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) · [ReadableByteStreamController: close() method](Web-API-ReadableByteStreamController-close--888c47ef97.md) · [ReadableByteStreamController: desiredSize property](Web-API-ReadableByteStreamController-desiredSize--3126f3dcfc.md) · [ReadableByteStreamController: enqueue() method](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md) · [ReadableByteStreamController: error() method](Web-API-ReadableByteStreamController-error--ae79d6784a.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ReadableByteStreamController`

## Reference text

*[worker availability: see upstream page]*

The **`ReadableByteStreamController`** interface of the [Streams API](Web-API-Streams_API--78e05f2d60.md) represents a controller for a [readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md).
It allows control of the state and internal queue of a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) with an underlying byte source, and enables efficient zero-copy transfer of data from the underlying source to a consumer when the stream's internal queue is empty.

An instance of this controller type is created if an `underlyingSource` object with the property `type="bytes"` is passed as an argument to the [`ReadableStream()` constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md).
The `underlyingSource` object may also define [`start()`](Web-API-ReadableStream-ReadableStream--98b96e3376.md) and [`pull()`](Web-API-ReadableStream-ReadableStream--98b96e3376.md) callback functions.
These are called with the controller as a parameter, in order to set up the underlying source, and request data when needed.

The underlying source uses the controller to supply data to the stream via its [`byobRequest`](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) property or [`enqueue()`](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md) method.
`byobRequest` is a [ReadableStreamBYOBRequest](Web-API-ReadableStreamBYOBRequest--11e6ef88f3.md) object that represents a pending request from a consumer to make a zero-copy transfer of data direct to a consumer.
`byobRequest` must be used to copy data if it exists (do not use `enqueue()` in this case)!
If the underlying source needs to pass data to the stream and `byobRequest` is `null` then the source can call `enqueue()` to add the data to the stream's internal queues.

Note that the `byobRequest` is only created in "BYOB mode" when there is a request from a reader and the stream's internal queue is empty.
"BYOB mode" is enabled when using a [ReadableStreamBYOBReader](Web-API-ReadableStreamBYOBReader--4611438168.md) (typically constructed by calling [ReadableStream.getReader()](Web-API-ReadableStream-getReader--e576c6161e.md) with the argument `{ mode: 'byob' }`).
It is also enabled when using a default reader and [`autoAllocateChunkSize`](Web-API-ReadableStream-ReadableStream--98b96e3376.md) is specified in the [`ReadableStream()` constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md).

An underlying byte source can also use the controller to [`close()`](Web-API-ReadableByteStreamController-close--888c47ef97.md) the stream when all the data has been sent and report errors from the underlying source using [`error()`](Web-API-ReadableByteStreamController-error--ae79d6784a.md).
The controller's [`desiredSize`](Web-API-ReadableByteStreamController-desiredSize--3126f3dcfc.md) property is used to apply "backpressure", informing the underlying source of the size of the internal queue (small values indicate that the queue is filling up, hinting to the underlying source that it is be desirable to pause or throttle the inflow).

Note that even though the controller is primarily used by the underlying byte source, there is no reason it cannot be stored used by other parts of the system to signal the stream.

## Constructor

None. `ReadableByteStreamController` instances are automatically created if an `underlyingSource` with the property `type="bytes"` is passed to the [`ReadableStream()` constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md).

## Instance properties

- [ReadableByteStreamController.byobRequest](Web-API-ReadableByteStreamController-byobRequest--a7e2706f88.md) *[read-only]*
  - : Returns the current BYOB pull request, or `null` if there no outstanding request.
- [ReadableByteStreamController.desiredSize](Web-API-ReadableByteStreamController-desiredSize--3126f3dcfc.md) *[read-only]*
  - : Returns the desired size required to fill the stream's internal queue.

## Instance methods

- [ReadableByteStreamController.close()](Web-API-ReadableByteStreamController-close--888c47ef97.md)
  - : Closes the associated stream.
- [ReadableByteStreamController.enqueue()](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md)
  - : Enqueues a given chunk in the associated stream.
- [ReadableByteStreamController.error()](Web-API-ReadableByteStreamController-error--ae79d6784a.md)
  - : Causes any future interactions with the associated stream to error.

## Examples

The controller is used by an underlying source to transfer or enqueue data, to signal that the stream has no more data (has closed) or has errored. It is also used to signal the underlying source from "upstream" of the desired data rate, using [desiredSize](Web-API-ReadableByteStreamController-desiredSize--3126f3dcfc.md).

The example in [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md), in particular [Creating a readable socket push byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md), show most of these cases.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController)

## See also

- [Streams API concepts](Web-API-Streams_API--78e05f2d60.md)
- [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
- [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md)
- [Web-streams-polyfill](https://github.com/MattiasBuelens/web-streams-polyfill)
