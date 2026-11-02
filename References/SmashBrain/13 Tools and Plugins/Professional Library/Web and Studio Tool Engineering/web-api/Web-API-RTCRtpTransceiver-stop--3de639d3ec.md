---
title: 'MDN — RTCRtpTransceiver: stop() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/stop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3247ac7cdbeb01472519abdf91b6bd2a138718c4bad06b7c569d8f531dd6624e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — RTCRtpTransceiver: stop() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/stop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/stop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/stop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpTransceiver.stop`

## Reference text

The **`stop()`** method in the [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) interface permanently stops the transceiver by stopping both the associated [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and
[RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md).

## Syntax

```js-nolint
stop()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `RTCPeerConnection`, of which the transceiver is a member, is closed.

## Description

When you call `stop()` on a transceiver, the sender immediately stops sending media and each of its RTP streams are closed using the [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) `"BYE"` message.
The receiver then stops receiving media; the receiver's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/track) is stopped, and the transceiver's [direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md) is changed to `stopped`.
Renegotiation is triggered by sending a [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event to the transceiver's [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), so that the connection can adapt to the change.

The method does nothing if the transceiver is already stopped.
You can check whether it has stopped by comparing [currentDirection](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md) to `"stopped"`.

> [!NOTE]
> Earlier versions of the specification used the deprecated [stopped](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/stopped) *[deprecated]* property to indicate if the transceiver has stopped.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/stop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/stop)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md)
- [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md)
