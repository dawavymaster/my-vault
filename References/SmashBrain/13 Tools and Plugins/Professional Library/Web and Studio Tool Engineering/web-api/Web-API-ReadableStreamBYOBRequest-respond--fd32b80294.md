---
title: 'MDN — ReadableStreamBYOBRequest: respond() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/respond
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7125643526b77e3cdf8ef0d014717f8b0de820d331294110063b43656f8083aa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — ReadableStreamBYOBRequest: respond() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) · [ReadableStreamBYOBRequest](Web-API-ReadableStreamBYOBRequest--11e6ef88f3.md) · [Using readable byte streams](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/respond) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobrequest/respond/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/readablestreambyobrequest/respond/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ReadableStreamBYOBRequest.respond`

## Reference text

*[worker availability: see upstream page]*

The **`respond()`** method of the [ReadableStreamBYOBRequest](Web-API-ReadableStreamBYOBRequest--11e6ef88f3.md) interface is used to signal to the associated [readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md) that the specified number of bytes were written into the [ReadableStreamBYOBRequest.view](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view).

After this method is called, the [view](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view) will be transferred and no longer modifiable.

## Syntax

```js-nolint
respond(bytesWritten)
```

### Parameters

- `bytesWritten`
  - : The number of bytes written into [ReadableStreamBYOBRequest.view](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view).

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The request does not have an associated [ReadableByteStreamController](Web-API-ReadableByteStreamController--25d2623528.md) or the view buffer is not detached/cannot be transferred into.

## Examples

The code below is taken from the live examples in [Using readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md).

The method is called by an underlying byte source as part of making a zero-copy transfer of data to fulfill a pending read request from a consumer.
The underlying source first writes data into the [ReadableStreamBYOBRequest.view](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/view) and then calls this `respond()` method to indicate _how_ much data was copied into the buffer, and cause the data to be transferred to the reader.

The code below shows this case using a hypothetical `readInto()` method to copy data into the view:

```js
const v = controller.byobRequest.view;
bytesRead = socket.readInto(v.buffer, v.byteOffset, v.byteLength);
controller.byobRequest.respond(bytesRead);
```

After the operation the `byobRequest.view` is detached and the request should be discarded.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/respond)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStreamBYOBRequest/respond)

## See also

- [Using readable byte stream](Web-API-Streams_API-Using_readable_byte_streams--a13c840365.md)
