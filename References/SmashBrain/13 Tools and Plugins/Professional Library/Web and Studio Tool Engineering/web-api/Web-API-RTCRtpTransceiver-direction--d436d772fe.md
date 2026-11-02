---
title: 'MDN — RTCRtpTransceiver: direction property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/direction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da7857db838f3369ae535eddb458a3645b0d42bcad7b8e546c721a63ffee1c63
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 457
---

# MDN — RTCRtpTransceiver: direction property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createAnswer() method](Web-API-RTCPeerConnection-createAnswer--cb4e8eaf38.md) · [RTCPeerConnection: createOffer() method](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/direction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/direction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/direction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpTransceiver.direction`

## Reference text

The [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) property **`direction`** is a string that indicates the transceiver's _preferred_ directionality.

The directionality indicates whether the transceiver will offer to send and/or receive [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) data, or whether it is inactive or stopped (terminated).
When setting the transceiver's direction, the value is not applied immediately.
The _current_ direction is indicated by the [currentDirection](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md) property.

## Value

A string with one of the following values:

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
    Setting this value when the transceiver is not already stopped raises a `TypeError`.
    - `RTCRtpSender`: Does _not_ offer to send RTP data, and will not do so.
    - `RTCRtpReceiver`: Does _not_ offer to receive RTP data and will not do so.

### Exceptions

When setting the value of `direction`, the following exception can occur:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The receiver's [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) is closed or the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) is stopped.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The value is being set to `stopped` when the current value is anything other than `stopped`.

## Description

The **`direction`** property can be used to set or get the transceiver's _preferred_ directionality.

Updating the directionality does not take effect immediately.
If the new value of `direction` is different from the existing value, renegotiation of the connection is required, so a [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event is sent to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).
A `direction` value (other than `stopped`) is then used by [RTCPeerConnection.createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) or [RTCPeerConnection.createAnswer()](Web-API-RTCPeerConnection-createAnswer--cb4e8eaf38.md) in order to generate the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) message created those methods.
For example, if the `direction` is specified as `"sendrecv"`, the corresponding SDP a-line indicates the directionality:

```plain
a=sendrecv
```

The new directionality takes effect once the negotiation process is completed and the new session description is successfully applied.

The transceiver's _current_ direction is indicated by the [currentDirection](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md) property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/direction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/direction)

## See also

- [RTCRtpTransceiver.currentDirection](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md)
