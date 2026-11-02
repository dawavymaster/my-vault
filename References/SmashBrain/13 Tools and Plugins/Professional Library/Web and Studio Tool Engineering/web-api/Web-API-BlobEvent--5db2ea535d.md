---
title: MDN — BlobEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fa5ef99ab52f9c4e5c2f0ba3e34be75ddba73a8e7356d5d6da5fa6a9f140930
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — BlobEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md) · [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blobevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/blobevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.BlobEvent`

## Reference text

The **`BlobEvent`** interface of the [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md) represents events associated with a [Blob](Web-API-Blob--ebae84163e.md). These blobs are typically, but not necessarily, associated with media content.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent)

## Constructor

- [BlobEvent()](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent/BlobEvent)
  - : Creates a `BlobEvent` event with the given parameters.

## Instance properties

_Inherits properties from its parent [Event](Web-API-Event--dafe6b375e.md)_.

- [BlobEvent.data](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent/data) *[read-only]*
  - : A [Blob](Web-API-Blob--ebae84163e.md) representing the data associated with the event. The event was fired on the [EventTarget](Web-API-EventTarget--2559768534.md) because of something happening on that specific [Blob](Web-API-Blob--ebae84163e.md).
- [BlobEvent.timecode](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent/timecode) *[read-only]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the difference between the timestamp of the first chunk in data and the timestamp of the first chunk in the first BlobEvent produced by this recorder. Note that the timecode in the first produced BlobEvent does not need to be zero.

## Instance methods

_No specific method; inherits methods from its parent [Event](Web-API-Event--dafe6b375e.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/BlobEvent)

## See also

- The [Event](Web-API-Event--dafe6b375e.md) base interface.
- [MediaStream Recording API](Web-API-MediaStream_Recording_API--de99f33d53.md): Sends `BlobEvent` objects each time a chunk of media is ready.
- [Using the MediaStream Recording API](Web-API-MediaStream_Recording_API-Using_the_MediaStream_Recording--522a5469d3.md)
