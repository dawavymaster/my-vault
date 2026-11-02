---
title: MDN — RTCRtpSender
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 34b6944788d2adc925aea05aa70de1fd8c7145cf40474d42a62c1770bbb185f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 372
---

# MDN — RTCRtpSender

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCPeerConnection: addTrack() method](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) · [RTCPeerConnection: getSenders() method](Web-API-RTCPeerConnection-getSenders--4ea4448812.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCRtpSender`

## Reference text

The **`RTCRtpSender`** interface provides the ability to control and obtain details about how a particular [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) is encoded and sent to a remote peer.

With it, you can configure the encoding used for the corresponding track, get information about the device's media capabilities, and so forth. You can also obtain access to an [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) which can be used to send [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) codes (to simulate the user pressing buttons on a telephone's dial pad) to the remote peer.

## Instance properties

- [RTCRtpSender.dtmf](Web-API-RTCRtpSender-dtmf--781a9a1b5e.md) *[read-only]*
  - : An [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) which can be used to send [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) tones using `telephone-event` payloads on the [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) session represented by the `RTCRtpSender` object. If `null`, the track and/or the connection doesn't support DTMF. Only audio tracks can support DTMF.
- [RTCRtpSender.track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track) *[read-only]*
  - : The [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) which is being handled by the `RTCRtpSender`. If `track` is `null`, the `RTCRtpSender` doesn't transmit anything.
- [RTCRtpSender.transport](Web-API-RTCRtpSender-transport--bd51be5183.md) *[read-only]*
  - : The [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) over which the sender is exchanging the RTP and RTCP packets used to manage transmission of media and control data. This value is `null` until the transport is established. When bundling is in use, more than transceiver may be sharing the same transport object.
- [RTCRtpSender.transform](Web-API-RTCRtpSender-transform--dd56f1f8e7.md)
  - : An [RTCRtpScriptTransform](Web-API-RTCRtpScriptTransform--c5d5c9ef1a.md)<!-- or [SFrameTransform](https://developer.mozilla.org/en-US/docs/Web/API/SFrameTransform) --> is used to insert a transform stream ([TransformStream](Web-API-TransformStream--11290d7e0d.md)) running in a worker thread into the sender pipeline, allowing stream transforms to be applied to encoded video and audio frames after they are output by a codec, and before they are sent.

### Obsolete properties

- `rtcpTransport` *[read-only]* *[deprecated]* [Upstream template: non-standard_inline]
  - : This property has been removed; the RTP and RTCP transports have been combined into a single transport. Use the [transport](Web-API-RTCRtpSender-transport--bd51be5183.md) property instead.

## Static methods

- [RTCRtpSender.getCapabilities()](Web-API-RTCRtpSender-getCapabilities_static--3384f97186.md)
  - : Returns an object describing the system's capabilities for sending a specified kind of media data.

## Instance methods

- [RTCRtpSender.getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md)
  - : Returns an object describing the current configuration for the encoding and transmission of media on the `track`.
- [RTCRtpSender.getStats()](Web-API-RTCRtpSender-getStats--715c5bd310.md)
  - : Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) which is fulfilled with a [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) which provides statistics data for all outbound streams being sent using this `RTCRtpSender`.
- [RTCRtpSender.setParameters()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md)
  - : Applies changes to parameters which configure how the `track` is encoded and transmitted to the remote peer.
- [RTCRtpSender.setStreams()](Web-API-RTCRtpSender-setStreams--66f414825f.md)
  - : Sets the [stream(s)](Web-API-MediaStream--61019d13ad.md) associated with the [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track) being transmitted by this sender.
- [RTCRtpSender.replaceTrack()](Web-API-RTCRtpSender-replaceTrack--28e76955c7.md)
  - : Attempts to replace the track currently being sent by the `RTCRtpSender` with another track, without performing renegotiation. This method can be used, for example, to toggle between the front- and rear-facing cameras on a device.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender)

## See also

- WebRTC API
- [RTCPeerConnection.addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md)
- [RTCPeerConnection.getSenders()](Web-API-RTCPeerConnection-getSenders--4ea4448812.md)
- [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)
