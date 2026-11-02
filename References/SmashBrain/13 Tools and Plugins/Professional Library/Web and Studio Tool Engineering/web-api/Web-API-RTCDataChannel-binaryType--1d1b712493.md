---
title: 'MDN — RTCDataChannel: binaryType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/binaryType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c758d809bac753f4c9449225442ea3b250d793627c564321a01339da2a7bc2c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — RTCDataChannel: binaryType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: message event](Web-API-RTCDataChannel-message_event--c49fe13d38.md) · [RTCDataChannel: send() method](Web-API-RTCDataChannel-send--1c090b4f40.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/binaryType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/binarytype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/binarytype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCDataChannel.binaryType`

## Reference text

The property **`binaryType`** on the
[RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) interface is a string which specifies
the type of object which should be used to represent binary data received
on the [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md). Values allowed by the
[WebSocket.binaryType](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/binaryType) property are also permitted here:
`blob` if [Blob](Web-API-Blob--ebae84163e.md) objects are being used or
`arraybuffer` if [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) objects are being used. The
default is `arraybuffer`.

When a binary message is received on the data channel, the resulting
[message](Web-API-RTCDataChannel-message_event--c49fe13d38.md) event's [MessageEvent.data](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/data) property is an object of
the type specified by the `binaryType`.

## Value

A string that can have one of these values:

- `"blob"`
  - : Received binary messages' contents will be contained in [Blob](Web-API-Blob--ebae84163e.md) objects.
- `"arraybuffer"`
  - : Received binary messages' contents will be contained in [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
    objects.

## Example

This code configures a data channel to receive binary data in
[ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) objects, and establishes a listener for [message](Web-API-RTCDataChannel-message_event--c49fe13d38.md)
events which constructs a string representing the received data as a list of hexadecimal
byte values.

```js
const dc = peerConnection.createDataChannel("Binary");
dc.binaryType = "arraybuffer";

dc.onmessage = (event) => {
  const byteArray = new Uint8Array(event.data);
  let hexString = "";

  byteArray.forEach((byte) => {
    hexString += `${byte.toString(16)} `;
  });
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/binaryType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/binaryType)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCDataChannel.send()](Web-API-RTCDataChannel-send--1c090b4f40.md)
