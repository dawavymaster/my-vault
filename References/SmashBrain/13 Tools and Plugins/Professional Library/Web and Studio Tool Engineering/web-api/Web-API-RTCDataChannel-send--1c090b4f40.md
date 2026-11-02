---
title: 'MDN — RTCDataChannel: send() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/send
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e711f861f194c6ab24fc4bfddec725cac8a8962d10737ac0fb8510cd65e07caf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — RTCDataChannel: send() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: close event](Web-API-RTCDataChannel-close_event--15691a96ab.md) · [RTCDataChannel: readyState property](Web-API-RTCDataChannel-readyState--3990cdc823.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/send) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/send/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/send/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCDataChannel.send`

## Reference text

The **`send()`** method of the
[RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) interface sends data across the data channel to the
remote peer.
This can be done any time except during the initial process of
creating the underlying transport channel. Data sent before connecting is buffered if
possible (or an error occurs if it's not possible), and is also buffered if sent while
the connection is closing or closed.

> [!NOTE]
> Different browsers have different limitations on the size of the message you can
> send. Specifications exist to define how to automatically fragment large messages, but
> not all browsers implement them, and those that do have various additional
> restrictions. This will get less complicated over time, but for now, if you have
> questions, see [Understanding message size limits](Web-API-WebRTC_API-Using_data_channels--1173e90511.md).

## Syntax

```js-nolint
send(data)
```

### Parameters

- `data`
  - : The data to transmit across the connection. This may be a string,
    a [Blob](Web-API-Blob--ebae84163e.md), an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), a [TypedArray](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md) or a [DataView](../web-javascript/Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md) object.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when the data channel has not finished establishing its own connection (that is, its
    [readyState](Web-API-RTCDataChannel-readyState--3990cdc823.md) is `connecting`). The data channel
    must establish its own connection because it uses a transport channel separate from that of the media content. This error occurs without sending or buffering the `data`.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when the specified `data` would need to be buffered, and there isn't room for it in the buffer.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the specified `data` is too large for the other peer to receive. Since
    there are multiple techniques for breaking up large data into smaller pieces for
    transfer, it's possible to encounter scenarios in which the other peer does not
    support the same ones. For example, if one peer is a modern browser that supports
    using the `EOR` (End of Record) flag to indicate when a received message is
    the last piece of a multi-part object sent using `send()`. For more
    information about message size restrictions, see
    [Understanding message size limits](Web-API-WebRTC_API-Using_data_channels--1173e90511.md).

## Examples

In this example, a routine called `sendMessage()` is created; it accepts an
object as input and sends to the remote peer, over the [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md), a
JSON string with the specified object and a timestamp.

```js
const pc = new RTCPeerConnection();
const dc = pc.createDataChannel("BackChannel");

function sendMessage(msg) {
  const obj = {
    message: msg,
    timestamp: new Date(),
  };
  dc.send(JSON.stringify(obj));
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/send)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/send)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCDataChannel.readyState](Web-API-RTCDataChannel-readyState--3990cdc823.md)
- [close](Web-API-RTCDataChannel-close_event--15691a96ab.md) event
