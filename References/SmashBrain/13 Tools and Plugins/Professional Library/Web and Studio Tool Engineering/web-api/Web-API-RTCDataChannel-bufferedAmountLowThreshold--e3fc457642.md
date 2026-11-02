---
title: 'MDN — RTCDataChannel: bufferedAmountLowThreshold property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmountLowThreshold
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c2991985dbc5dea9bc5900cbe6509801f8a3f1ec02e7ef931ac53c7998e69e67
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
---

# MDN — RTCDataChannel: bufferedAmountLowThreshold property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: bufferedAmount property](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md) · [RTCDataChannel: bufferedamountlow event](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) · [RTCDataChannel: send() method](Web-API-RTCDataChannel-send--1c090b4f40.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmountLowThreshold) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/bufferedamountlowthreshold/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/bufferedamountlowthreshold/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCDataChannel.bufferedAmountLowThreshold`

## Reference text

The `RTCDataChannel` property
**`bufferedAmountLowThreshold`** is used to specify the number
of bytes of buffered outgoing data that is considered "low." The default value is
0\. When the number of buffered outgoing bytes, as indicated by the
[bufferedAmount](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md) property, falls to or
below this value, a [bufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) event is fired. This event may be
used, for example, to implement code which queues more messages to be sent whenever
there's room to buffer them. Listeners may be added with
[onbufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) or
[addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md).

The user agent may implement the process of actually sending data in any way it
chooses; this may be done periodically during the event loop or truly asynchronously. As
messages are actually sent, this value is reduced accordingly.

> [!NOTE]
> `bufferedamountlow` events are not fired after the data channel is closed.

## Value

The number of queued outgoing data bytes below which the buffer is considered to be
"low."

## Example

In this snippet of code, `bufferedAmountLowThreshold` is set to 64kB, and a
handler for the [bufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) event is established by setting the
[onbufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) property to a function which should
send more data into the buffer by calling [send()](Web-API-RTCDataChannel-send--1c090b4f40.md).

```js
const dc = peerConnection.createDataChannel("File Transfer");
dc.bufferedAmountLowThreshold = 65535;

dc.onbufferedamountlow = () => {
  /* use send() to queue more data to be sent */
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmountLowThreshold)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedAmountLowThreshold)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCDataChannel.bufferedAmount](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md)
- [bufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md) event
