---
title: 'MDN — RTCPeerConnection: datachannel event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/datachannel_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29fb7ed106700da039f12c84ca91fda5fe0bbd3ccf221b4148b5f80a9d4558e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — RTCPeerConnection: datachannel event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createDataChannel() method](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/datachannel_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/datachannel_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/datachannel_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCPeerConnection.datachannel_event`

## Reference text

A **`datachannel`** event is sent to an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) instance when an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) has been added to the connection, as a result of the remote peer calling [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md).

> [!NOTE]
> This event is _not_ dispatched when the local end of the connection creates the channel.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("datachannel", (event) => { })

ondatachannel = (event) => { }
```

## Event type

An [RTCDataChannelEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/datachannel_event)

## Examples

This example sets up a function that handles `datachannel` events by gathering the information needed to communicate with the newly added [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) and by adding event handlers for the events that occur on that channel.

```js
pc.addEventListener("datachannel", (ev) => {
  receiveChannel = ev.channel;
  receiveChannel.onmessage = myHandleMessage;
  receiveChannel.onopen = myHandleOpen;
  receiveChannel.onclose = myHandleClose;
});
```

`receiveChannel` is set to the value of the event's [channel](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelEvent/channel) property, which specifies the `RTCDataChannel` object representing the data channel linking the remote peer to the local one.

This same code can also instead use the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface's `ondatachannel` event handler property, like this:

```js
pc.ondatachannel = (ev) => {
  receiveChannel = ev.channel;
  receiveChannel.onmessage = myHandleMessage;
  receiveChannel.onopen = myHandleOpen;
  receiveChannel.onclose = myHandleClose;
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/datachannel_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/datachannel_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)
- [A simple RTCDataChannel sample](Web-API-WebRTC_API-Simple_RTCDataChannel_sample--76cf895c2b.md)
- [RTCDataChannelEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelEvent)
- [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md)
