---
title: 'MDN — Blob: stream() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Blob/stream
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 271fa34b606fe0bd80045465db068a532c733cf9686fae311b2fe55f544334ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — Blob: stream() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [ReadableStream: getReader() method](Web-API-ReadableStream-getReader--e576c6161e.md) · [ReadableStream: pipeThrough() method](Web-API-ReadableStream-pipeThrough--9a7947e485.md) · [ReadableStream: pipeTo() method](Web-API-ReadableStream-pipeTo--9988fbe21e.md) · [ReadableStream: tee() method](Web-API-ReadableStream-tee--3da9cf3306.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Blob/stream) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/stream/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blob/stream/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Blob.stream`

## Reference text

*[worker availability: see upstream page]*

The **`stream()`** method of the [Blob](Web-API-Blob--ebae84163e.md) interface returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) which upon reading returns the data contained within the `Blob` as chunks of raw bytes.

## Syntax

```js-nolint
stream()
```

### Parameters

None.

### Return value

A [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) which, upon reading, returns the contents of the
`Blob`.

## Usage notes

With `stream()` and the returned [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md), you gain
several interesting capabilities:

- Call [getReader()](Web-API-ReadableStream-getReader--e576c6161e.md) on the returned stream
  to get an object to use to read the data from the blob using methods such as the
  [ReadableStreamDefaultReader](Web-API-ReadableStreamDefaultReader--4c24c78c2b.md) interface's
  [read()](Web-API-ReadableStreamDefaultReader-read--3d3dd8da97.md) method.
- Call the returned stream's [pipeTo()](Web-API-ReadableStream-pipeTo--9988fbe21e.md) method
  to pipe the blob's data to a writable stream.
- Call the returned stream's [tee()](Web-API-ReadableStream-tee--3da9cf3306.md) method to
  **tee** the readable stream. This returns an array containing two new
  `ReadableStream` objects, each of which returns the contents of the
  `Blob`.
- Call the returned stream's [pipeThrough()](Web-API-ReadableStream-pipeThrough--9a7947e485.md) method to pipe the stream through a [TransformStream](Web-API-TransformStream--11290d7e0d.md) or any other readable and writable pair.
  > [!NOTE]
  > [Blob.textStream()](https://developer.mozilla.org/en-US/docs/Web/API/Blob/textStream) is a useful shortcut that immediately returns a `ReadableStream` of UTF-8 text chunks.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob/stream)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Blob/stream)

## See also

- [Response.body](Web-API-Response-body--a1c3317f9c.md)
- [Streams API](Web-API-Streams_API--78e05f2d60.md)
