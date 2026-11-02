---
title: MDN — RTCDataChannel
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad1a2ae3c6ce6681493da2e46279cbd392a0e95c07a6f217461e522b2508c0a8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 633
---

# MDN — RTCDataChannel

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Blob](Web-API-Blob--ebae84163e.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [RTCDataChannel: binaryType property](Web-API-RTCDataChannel-binaryType--1d1b712493.md) · [RTCDataChannel: bufferedAmount property](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md) · [RTCDataChannel: bufferedAmountLowThreshold property](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md) · [RTCDataChannel: bufferedamountlow event](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCDataChannel`

## Reference text

The **`RTCDataChannel`** interface represents a network channel which can be used for bidirectional peer-to-peer transfers of arbitrary data. Every data channel is associated with an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), and each peer connection can have up to a theoretical maximum of 65,534 data channels (the actual limit may vary from browser to browser).

To create a data channel and ask a remote peer to join you, call the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s [createDataChannel()](Web-API-RTCPeerConnection-createDataChannel--7950725b08.md) method. The peer being invited to exchange data receives a [datachannel](Web-API-RTCPeerConnection-datachannel_event--19e11b55b9.md) event (which has type [RTCDataChannelEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannelEvent)) to let it know the data channel has been added to the connection.

`RTCDataChannel` is a [transferable object](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel)

## Instance properties

_Also inherits properties from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [binaryType](Web-API-RTCDataChannel-binaryType--1d1b712493.md)
  - : A string specifying the type of object
    that should be used to represent binary data received on the `RTCDataChannel`.
    Values are the same as allowed on the [WebSocket.binaryType](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/binaryType) property:
    `blob` if [Blob](Web-API-Blob--ebae84163e.md) objects are being used,
    or `arraybuffer` if [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) objects are being used.
    The default is `arraybuffer`.
- [bufferedAmount](Web-API-RTCDataChannel-bufferedAmount--35a1bc1e4f.md) *[read-only]*
  - : Returns the number of bytes of data
    currently queued to be sent over the data channel.
- [bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md)
  - : Specifies the number of bytes of buffered outgoing data that is considered "low".
    The default value is 0.
- [id](Web-API-RTCDataChannel-id--c7b233aff4.md) *[read-only]*
  - : Returns an ID number (between 0 and 65,534)
    which uniquely identifies the `RTCDataChannel`.
- [label](Web-API-RTCDataChannel-label--2248a95d39.md) *[read-only]*
  - : Returns a string that contains a name describing the data channel.
    These labels are not required to be unique.
- [maxPacketLifeTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/maxPacketLifeTime) *[read-only]*
  - : Returns the amount of time,
    in milliseconds,
    the browser is allowed to take to attempt to transmit a message,
    as set when the data channel was created,
    or `null`.
- [maxRetransmits](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/maxRetransmits) *[read-only]*
  - : Returns the maximum number of times
    the browser should try to retransmit a message before giving up,
    as set when the data channel was created,
    or `null`, which indicates that there is no maximum.
- [negotiated](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/negotiated) *[read-only]*
  - : Indicates
    whether the `RTCDataChannel`'s connection was negotiated by the Web app
    (`true`)
    or by the WebRTC layer (`false`).
    The default is `false`.
- [ordered](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/ordered) *[read-only]*
  - : Indicates whether or not the data channel guarantees in-order delivery of messages;
    the default is `true`, which indicates that the data channel is indeed ordered.
- [priority](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/priority) *[read-only]* *[experimental]*
  - : Returns a string indicating the priority of the data channel,
    as set when the data channel was created, or as assigned by the user agent.
    Possible values are `"very-low"`, `"low"`, `"medium"`, or `"high"`.
- [protocol](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/protocol) *[read-only]*
  - : Returns a string containing the name of the subprotocol in use.
    If no protocol was specified
    when the data channel was created,
    then this property's value is the empty string (`""`).
- [readyState](Web-API-RTCDataChannel-readyState--3990cdc823.md) *[read-only]*
  - : Returns a string
    which indicates the state of the data channel's underlying data connection.
    It can have one of the following values:
    `connecting`, `open`, `closing`, or `closed`.

### Obsolete properties

- [reliable](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/reliable) *[read-only]* *[deprecated]* [Upstream template: Non-standard_Inline]
  - : Indicates whether or not the data channel is _reliable_.

## Instance methods

_Also inherits methods from [EventTarget](Web-API-EventTarget--2559768534.md)._

- [close()](Web-API-RTCDataChannel-close--33c57595e4.md)
  - : Closes the `RTCDataChannel`.
    Either peer is permitted to call this method
    to initiate closure of the channel.
- [send()](Web-API-RTCDataChannel-send--1c090b4f40.md)
  - : Sends data across the data channel to the remote peer.

## Events

- [bufferedamountlow](Web-API-RTCDataChannel-bufferedamountlow_event--36bb0378d6.md)
  - : Sent
    when the number of bytes of data in the outgoing data buffer
    falls below the value specified by [bufferedAmountLowThreshold](Web-API-RTCDataChannel-bufferedAmountLowThreshold--e3fc457642.md).
- [close](Web-API-RTCDataChannel-close_event--15691a96ab.md)
  - : Sent when the underlying data transport closes.
- [closing](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/closing_event)
  - : Sent when the underlying data transport is about to start closing.
- [error](Web-API-RTCDataChannel-error_event--a2139e54a0.md)
  - : Sent when an error occurs on the data channel.
- [message](Web-API-RTCDataChannel-message_event--c49fe13d38.md)
  - : Sent when a message has been received from the remote peer.
    The message contents can be found
    in the event's [data](https://developer.mozilla.org/en-US/docs/Web/API/MessageEvent/data) property.
- [open](Web-API-RTCDataChannel-open_event--1a8744f78c.md)
  - : Sent when the data channel is first opened,
    or when an existing data channel's underlying connection re-opens.

## Data format

The underlying data format is defined by the IEEE specification [SDP Offer/Answer Procedures for SCTP over DTLS Transport(RFC 8841)](https://datatracker.ietf.org/doc/rfc8841/). The current format specifies its protocol as either `"UDP/DTLS/SCTP"` (UDP carrying DTLS carrying SCTP) or `"TCP/DTLS/SCTP"` (TCP carrying DTLS carrying SCTP). Older browsers may only specify `"DTLS/SCTP"`.

## Example

```js
const pc = new RTCPeerConnection();
const dc = pc.createDataChannel("my channel");

dc.onmessage = (event) => {
  console.log(`received: ${event.data}`);
};

dc.onopen = () => {
  console.log("datachannel open");
};

dc.onclose = () => {
  console.log("datachannel close");
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
