---
title: 'MDN — RTCDataChannel: readyState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/readyState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c3488b349a2566048e2e3d18a6b9ebcf5fb1352526566153b2f520f31d6f67d5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 198
---

# MDN — RTCDataChannel: readyState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCPeerConnection: createDataChannel() method](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) · [RTCPeerConnection: datachannel event](Web-API-RTCPeerConnection-datachannel_event--19e11b55b9.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/readyState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/readystate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/readystate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCDataChannel.readyState`

## Reference text

The read-only `RTCDataChannel` property **`readyState`** returns a string which indicates the state of the data channel's underlying data connection.

## Values

A string indicating the current state of the underlying data transport, which is one of the following values:

- `connecting`
  - : The user agent (browser) is in the process of creating the underlying data transport;
    this is the state of a new [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) after being created by [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md),
    on the peer which started the connection process.
- `open`
  - : The underlying data transport has been established
    and data can be transferred bidirectionally across it.
    This is the default state of a new [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) created by the WebRTC layer
    when the remote peer created the channel
    and delivered it to the site or app
    in a [datachannel](Web-API-RTCPeerConnection-datachannel_event--19e11b55b9.md) event.
- `closing`
  - : The process of closing the underlying data transport has begun.
    It is no longer possible to queue new messages to be sent,
    but previously queued messages may still be send or received
    before entering the `closed` state.
- `closed`
  - : The underlying data transport has closed,
    or the attempt to make the connection failed.

## Example

```js
const dataChannel = peerConnection.createDataChannel("File Transfer");
const sendQueue = [];

function sendMessage(msg) {
  switch (dataChannel.readyState) {
    case "connecting":
      console.log(`Connection not open; queueing: ${msg}`);
      sendQueue.push(msg);
      break;
    case "open":
      sendQueue.forEach((msg) => dataChannel.send(msg));
      break;
    case "closing":
      console.log(`Attempted to send message while closing: ${msg}`);
      break;
    case "closed":
      console.log("Error! Attempt to send while connection closed.");
      break;
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/readyState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/readyState)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [Using WebRTC data channels](Web-API-WebRTC_API-Using_data_channels--1173e90511.md)
- [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)
- [RTCPeerConnection.createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md)
