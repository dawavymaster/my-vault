---
title: 'MDN — RTCRtpTransceiver: currentDirection property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/currentDirection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd000e6c0b9b1c20f44a8321ac1a7329e1b18eece52520c68a54748010fa5c70
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 326
---

# MDN — RTCRtpTransceiver: currentDirection property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) · [RTCRtpTransceiver: direction property](Web-API-RTCRtpTransceiver-direction--d436d772fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/currentDirection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/currentdirection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/currentdirection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpTransceiver.currentDirection`

## Reference text

The read-only [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) property **`currentDirection`** is a string which indicates the current negotiated directionality of the transceiver.

The directionality indicates whether the transceiver will offer to send and/or receive [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) data, or whether it is inactive or stopped and won't send or receive data.

The transceiver's preferred directionality can be set and read using the [direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md) property.
Changing the `direction` triggers a renegotiation, which may eventually result in the `currentDirection` also changing.

## Value

The value is initially `null`, prior to negotiation using an offer/answer.

After negotiation the value is a string with one of the following values:

- `"sendrecv"`
  - : Transceiver offers to send and receive RTP data:
    - `RTCRtpSender`: Offers to send RTP data, and will do so if the remote peer accepts the connection and at least one of the sender's encodings is active.
    - `RTCRtpReceiver`: Offers to receive RTP data, and does so if the remote peer accepts.
- `"sendonly"`
  - : Transceiver offers to send but not receive RTP data:
    - `RTCRtpSender`: Offers to send RTP data, and will do so if the remote peer accepts the connection and at least one of the sender's encodings is active.
    - `RTCRtpReceiver`: Does _not_ offer to receive RTP data and will not do so.
- `"recvonly"`
  - : Transceiver offers to receive but not set RTP data:
    - `RTCRtpSender`: Does _not_ offer to send RTP data, and will not do so.
    - `RTCRtpReceiver`: Offers to receive RTP data, and will do so if the remote peer offers.
- `"inactive"`
  - : Transceiver is inactive:
    - `RTCRtpSender`: Does _not_ offer to send RTP data, and will not do so.
    - `RTCRtpReceiver`: Does _not_ offer to receive RTP data and will not do so.
- `"stopped"`
  - : This is the terminal state of the transceiver.
    The transceiver is stopped and will not send or receive RTP data or offer to do so.
    - `RTCRtpSender`: Does _not_ offer to send RTP data, and will not do so.
    - `RTCRtpReceiver`: Does _not_ offer to receive RTP data and will not do so.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/currentDirection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/currentDirection)

## See also

- [RTCRtpTransceiver.direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md)
