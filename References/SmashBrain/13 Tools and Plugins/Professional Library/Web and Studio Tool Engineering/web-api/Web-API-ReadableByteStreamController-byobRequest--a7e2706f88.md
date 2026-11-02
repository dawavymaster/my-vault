---
title: 'MDN — ReadableByteStreamController: byobRequest property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/byobRequest
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2b8dc1c7e413c4d54c46a25e4e58c2407d7d7b13bccc5eae2d4e1570e96f6bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — ReadableByteStreamController: byobRequest property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableByteStreamController: enqueue() method](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md) · [ReadableStreamBYOBRequest](Web-API-ReadableStreamBYOBRequest--11e6ef88f3.md) · [ReadableStreamBYOBRequest: respond() method](Web-API-ReadableStreamBYOBRequest-respond--fd32b80294.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/byobRequest) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/byobrequest/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablebytestreamcontroller/byobrequest/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.ReadableByteStreamController.byobRequest`

## Reference text

*[worker availability: see upstream page]*

The **`byobRequest`** read-only property of the [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) interface returns the current BYOB request, or `null` if there are no pending requests.

An underlying byte source should check this property, and use it to write data to the stream if it exists (rather than using [ReadableByteStreamController.enqueue()](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md)).
This will result in an efficient zero-byte transfer of the data to the consumer.

## Value

A [ReadableStreamBYOBRequest](Web-API-ReadableStreamBYOBRequest--11e6ef88f3.md) object instance, or `null`.

## Examples

The example in [Using readable byte streams > Creating a readable socket push byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) shows how you use a `byobRequest` to transfer data (if it exists), or otherwise copy the data to the stream's internal queues using [ReadableByteStreamController.enqueue()](Web-API-ReadableByteStreamController-enqueue--fdf18d10b7.md).

The relevant code is reproduced below.
If the `byobRequest` exists, data is read into [controller.byobRequest.view](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view), and then [ReadableStreamBYOBRequest.respond()](Web-API-ReadableStreamBYOBRequest-respond--fd32b80294.md) is called to signal the amount of data that is ready to transfer.

```js
if (controller.byobRequest) {
  const v = controller.byobRequest.view;
  bytesRead = socket.readInto(v.buffer, v.byteOffset, v.byteLength);
  if (bytesRead === 0) {
    controller.close();
  }
  controller.byobRequest.respond(bytesRead);
} else {
  // Write to data using enqueue().
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/byobRequest)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableByteStreamController/byobRequest)

## See also

- [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
- [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md)
