---
title: MDN — RTCSctpTransport
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 02034cce89941535782efe91130db7f1f35f7734b89d368ffd296ce7b127914c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — RTCSctpTransport

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget](Web-API-EventTarget--2559768534.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: send() method](Web-API-RTCDataChannel-send--1c090b4f40.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcsctptransport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcsctptransport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCSctpTransport`

## Reference text

The **`RTCSctpTransport`** interface provides information which describes a Stream Control Transmission Protocol (**[SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP)**) transport. This provides information about limitations of the transport, but also provides a way to access the underlying Datagram Transport Layer Security (**[DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS)**) transport over which SCTP packets for all of an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s data channels are sent and received.

You don't create `RTCSctpTransport` objects yourself; instead, you get access to the `RTCSctpTransport` for a given `RTCPeerConnection` through its **[sctp](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/sctp)** property.

Possibly the most useful property on this interface is its [`maxMessageSize`](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/maxMessageSize) property, which you can use to determine the upper limit on the size of messages you can send over a data channel on the peer connection.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport)

## Instance properties

_Also inherits properties from: [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [RTCSctpTransport.maxChannels](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/maxChannels) *[read-only]*
  - : An integer value indicating the maximum number of [`RTCDataChannel`](Web-API-RTCDataChannel--672000652b.md) objects that can be opened simultaneously.
- [RTCSctpTransport.maxMessageSize](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/maxMessageSize) *[read-only]*
  - : An integer value indicating the maximum size, in bytes, of a message which can be sent using the [RTCDataChannel.send()](Web-API-RTCDataChannel-send--1c090b4f40.md) method.
- [RTCSctpTransport.state](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/state) *[read-only]*
  - : A string enumerated value indicating the state of the SCTP transport.
- [RTCSctpTransport.transport](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/transport) *[read-only]*
  - : An [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) object representing the [DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS) transport used for the transmission and receipt of data packets.

## Events

Listen to these events using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

- [statechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/statechange_event)
  - : Sent when the [RTCSctpTransport.state](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport/state) changes.

## Instance methods

_This interface has no methods, but inherits methods from: [EventTarget](Web-API-EventTarget--2559768534.md)._

## Example

TBD

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCSctpTransport)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [RTCPeerConnection.sctp](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/sctp)
