---
title: 'MDN — RTCDataChannel: bufferedamountlow event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedamountlow_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed53fd0008eea128eee0da73c30bb50bceab56dc2e53228ae16086abf667416c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 175
---

# MDN — RTCDataChannel: bufferedamountlow event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: bufferedAmount property](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md) · [RTCDataChannel: bufferedAmountLowThreshold property](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md) · [RTCPeerConnection: createDataChannel() method](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedamountlow_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/bufferedamountlow_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/bufferedamountlow_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCDataChannel.bufferedamountlow_event`

## Reference text

A **`bufferedamountlow`** event is sent to an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) when the number of bytes currently in the outbound data transfer buffer ([bufferedAmount](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md)) falls from above to below or equal the threshold specified in [bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md).

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("bufferedamountlow", (event) => { })

onbufferedamountlow = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

This example sets up a handler for `bufferedamountlow` to request more data any time the data channel's buffer falls below the number of bytes specified by [bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md), which we have set to 65536. In other words, we'll try to keep at least 64kB of data in the buffer, reading 64kB at a time from the source.

```js
let pc = new RTCPeerConnection();
let dc = pc.createDataChannel("SendFile");
// Replace with your own source object, such as a file handle
let source = null;
dc.bufferedAmountLowThreshold = 65536;

pc.addEventListener("bufferedamountlow", (ev) => {
  if (source.position <= source.length) {
    dc.send(source.readFile(65536));
  }
});
```

After creating the `RTCPeerConnection`, this calls [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) to create the data channel. Then a listener is created for `bufferedamountlow` to refill the incoming data buffer any time its contents fall below 65536 bytes.

You can also set up a listener for `bufferedamountlow` using its event handler property, `onbufferedamountlow`:

```js
pc.onbufferedamountlow = (ev) => {
  if (source.position <= source.length) {
    dc.send(source.readFile(65536));
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedamountlow_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/bufferedamountlow_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCDataChannel.bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md)
