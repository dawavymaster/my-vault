---
title: 'MDN — TransformStreamDefaultController: desiredSize property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/desiredSize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b2f35ab13cae44a00ca708eb99bf402133d4d4f7bd9fb54dc9d8341c9931f43d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — TransformStreamDefaultController: desiredSize property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [Streams API concepts](Web-API-Streams_API-Concepts--1cad36b13f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/desiredSize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transformstreamdefaultcontroller/desiredsize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/transformstreamdefaultcontroller/desiredsize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.TransformStreamDefaultController.desiredSize`

## Reference text

*[worker availability: see upstream page]*

The **`desiredSize`** read-only property of the [TransformStreamDefaultController](https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController) interface returns the desired size to fill the queue of the associated [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).

The internal queue of a `ReadableStream` contains chunks that have been enqueued, but not yet read. The browser determines the **desired size** to fill the stream, and it is this value returned by the `desiredSize` property.

If the `desiredSize` is `0` then the queue is full. Therefore you can use this information to [manually apply backpressure](Web-API-Streams_API-Concepts--1cad36b13f.md) to manage the queue.

## Value

A number, or `null`.

The number can be negative if the queue is over-full. When a custom readable queuing strategy is used, its chunk sizes can cause the number to have a fractional component. The value is `null` if the readable side has errored and `0` if it is closed.

## Examples

In the next example the `desiredSize` is logged to the console.

```js
console.log(controller.desiredSize);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/desiredSize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TransformStreamDefaultController/desiredSize)
