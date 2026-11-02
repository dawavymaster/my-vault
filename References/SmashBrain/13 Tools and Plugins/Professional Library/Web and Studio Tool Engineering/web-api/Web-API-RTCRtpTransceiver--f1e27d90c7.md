---
title: MDN — RTCRtpTransceiver
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7a9004babcb5e39a489fc308e4561c5aeffcbfcbf4b1ee804adff449197ef544
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 336
---

# MDN — RTCRtpTransceiver

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCPeerConnection: addTrack() method](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) · [RTCPeerConnection: addTransceiver() method](Web-API-RTCPeerConnection-addTransceiver--4bbf59115b.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [RTCRtpTransceiver: currentDirection property](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCRtpTransceiver`

## Reference text

The WebRTC interface **`RTCRtpTransceiver`** describes a permanent pairing of an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md), along with some shared state.

Each [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) media section describes one bidirectional SRTP ("Secure Real Time Protocol") stream (excepting the media section for [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md), if present).
This pairing of send and receive SRTP streams is significant for some applications, so `RTCRtpTransceiver` is used to represent this pairing, along with other important state from the media section.
Each non-disabled SRTP media section is always represented by exactly one transceiver.

A transceiver is uniquely identified using its [mid](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/mid) property, which is the same as the media ID (`mid`) of its corresponding m-line. An `RTCRtpTransceiver` is **associated** with an m-line if its `mid` is non-null; otherwise it's considered disassociated.

## Instance properties

- [currentDirection](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md) *[read-only]*
  - : A read-only string which indicates the transceiver's current negotiated directionality, or `null` if the transceiver has never participated in an exchange of offers and answers.
    To change the transceiver's directionality, set the value of the [direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md) property.
- [direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md)
  - : A string which is used to set the transceiver's desired direction.
- [mid](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/mid) *[read-only]*
  - : The media ID of the m-line associated with this transceiver. This association is established, when possible, whenever either a local or remote description is applied. This field is `null` before a description containing the corresponding m-line is applied, or if a rollback undoes that association.
- [receiver](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/receiver) *[read-only]*
  - : The [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) object that handles receiving and decoding incoming media.
- [sender](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/sender) *[read-only]*
  - : The [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) object responsible for encoding and sending data to the remote peer.
- [stopped](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/stopped) *[read-only]* *[deprecated]* [Upstream template: non-standard_inline]
  - : Indicates whether or not sending and receiving using the paired `RTCRtpSender` and `RTCRtpReceiver` has been permanently disabled, either due to SDP offer/answer, or due to a call to [stop()](Web-API-RTCRtpTransceiver-stop--3de639d3ec.md).

## Instance methods

- [setCodecPreferences()](Web-API-RTCRtpTransceiver-setCodecPreferences--2b19d88a18.md)
  - : Configures the transceiver's preferred list of codecs, overriding [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) settings.
- [stop()](Web-API-RTCRtpTransceiver-stop--3de639d3ec.md)
  - : Permanently stops the `RTCRtpTransceiver`.
    The associated sender stops sending data, and the associated receiver likewise stops receiving and decoding incoming data.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md)
- [RTCPeerConnection.addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) and [RTCPeerConnection.addTransceiver()](Web-API-RTCPeerConnection-addTransceiver--4bbf59115b.md) both create transceivers
- [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) and [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
