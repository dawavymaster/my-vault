---
title: 'MDN — ReadableStream: pipeThrough() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/pipeThrough
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 748fa22788f55777f4a4de6b531c2db23958c1418082890ac3e89fbcbc9f5c53
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 335
---

# MDN — ReadableStream: pipeThrough() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: ReadableStream() constructor](Web-API-ReadableStream-ReadableStream--98b96e3376.md) · [Using readable streams](Web-API-Streams_API-Using_readable_streams--df4d53a503.md) · [TextDecoder](Web-API-TextDecoder--9deba5742e.md) · [TransformStream](Web-API-TransformStream--11290d7e0d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/pipeThrough) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/pipethrough/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestream/pipethrough/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ReadableStream.pipeThrough`

## Reference text

*[worker availability: see upstream page]*

The **`pipeThrough()`** method of the [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) interface provides a chainable way of piping the current stream through a transform stream or any other writable/readable pair.

Piping a stream will generally lock it for the duration of the pipe, preventing other readers from locking it.

## Syntax

```js-nolint
pipeThrough(transformStream)
pipeThrough(transformStream, options)
```

### Parameters

- `transformStream`
  - : A [TransformStream](Web-API-TransformStream--11290d7e0d.md) (or an object with the structure `{writable, readable}`) consisting of a readable stream and a writable stream working together to transform some data from one form to another.
    Data written to the `writable` stream can be read in some transformed state by the `readable` stream.
    For example, a [TextDecoder](Web-API-TextDecoder--9deba5742e.md), has bytes written to it and strings read from it, while a video decoder has encoded bytes written to it and uncompressed video frames read from it.

- `options` *[optional]*
  - : The options that should be used when piping to the `writable` stream.
    Available options are:
    - `preventClose`
      - : If this is set to `true`, closing the source `ReadableStream` will no longer cause the destination `WritableStream` to be closed.

    - `preventAbort`
      - : If this is set to `true`, errors in the source `ReadableStream` will no longer abort the destination `WritableStream`.

    - `preventCancel`
      - : If this is set to `true`, errors in the destination `WritableStream` will no longer cancel the source `ReadableStream`.

    - `signal`
      - : If set to an [`AbortSignal`](Web-API-AbortSignal--c81bb27051.md) object, ongoing pipe operations can then be aborted via the corresponding [`AbortController`](https://developer.mozilla.org/en-US/docs/Web/API/AbortController).

### Return value

The `readable` side of the `transformStream`.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `writable` and/or `readable` property of `transformStream` are undefined.

## Examples

In the following example (see [Unpack chunks of a PNG](https://mdn.github.io/dom-examples/streams/png-transform-stream/) for the full code running live, and [png-transform-stream](https://github.com/mdn/dom-examples/tree/main/streams/png-transform-stream) for the source code), an image is fetched and its body retrieved as a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).

Next, we log the contents of the readable stream, use `pipeThrough()` to send it to a new function that creates a gray-scaled version of the stream, then log the new stream's contents too.

```js
// Fetch the original image
fetch("png-logo.png")
  // Retrieve its body as ReadableStream
  .then((response) => response.body)
  .then((rs) => logReadableStream("Fetch Response Stream", rs))
  // Create a gray-scaled PNG stream out of the original
  .then((body) => body.pipeThrough(new PNGTransformStream()))
  .then((rs) => logReadableStream("PNG Chunk Stream", rs));
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/pipeThrough)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream/pipeThrough)

## See also

- [ReadableStream()](Web-API-ReadableStream-ReadableStream--98b96e3376.md) constructor
- [Pipe chains](Web-API-Streams_API-Using_readable_streams--df4d53a503.md)
