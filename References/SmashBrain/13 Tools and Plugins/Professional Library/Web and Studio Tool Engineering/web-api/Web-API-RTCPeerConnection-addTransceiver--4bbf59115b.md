---
title: 'MDN — RTCPeerConnection: addTransceiver() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addTransceiver
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 488b43415fbe286e40366ccf8582c3224084bbd933902be04d1d4f3f71fc562d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — RTCPeerConnection: addTransceiver() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaStream](Web-API-MediaStream--61019d13ad.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addTrack() method](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addTransceiver) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/addtransceiver/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/addtransceiver/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.addTransceiver`

## Reference text

The **`addTransceiver()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface creates a new [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) and adds it to the set of transceivers associated with the `RTCPeerConnection`.
Each transceiver represents a bidirectional stream, with both an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) associated with it.

## Syntax

```js-nolint
addTransceiver(trackOrKind)
addTransceiver(trackOrKind, init)
```

### Parameters

- `trackOrKind`
  - : A [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) to associate with the transceiver, or a string which is used as the [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) of the receiver's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpReceiver/track), and by extension of the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) itself.
- `init` *[optional]*
  - : An object for specifying any options when creating the new transceiver.
    Possible values are:
    - `direction` *[optional]*
      - : The new transceiver's preferred directionality. This value is used to initialize the new [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) object's [RTCRtpTransceiver.direction](Web-API-RTCRtpTransceiver-direction--d436d772fe.md) property.
    - `sendEncodings` *[optional]*
      - : An array of encodings to allow when sending RTP media from the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).
        This is the same as the [`parameter.encodings`](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md) array passed to [RTCRtpSender.setParameters()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md).
    - `streams` *[optional]*
      - : A list of [MediaStream](Web-API-MediaStream--61019d13ad.md) objects to add to the transceiver's [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md); when the remote peer's [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)'s [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/track_event) event occurs, these are the streams that will be specified by that event.

### Return value

The [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) object which will be used to exchange the media data.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `trackOrKind` was not either `"audio"` or `"video"`.

    If the `sendEncodings` argument is used, this error may also be thrown if there is a badly formatted `rid` member, some but not all encodings contain a `rid` member, or different encodings have the same `rid` value.

- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if any of the `sendEncodings` encodings have a `maxFramerate` value less than 0.0, or a `scaleResolutionDownBy` value of less than 1.0.

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the method is called when the associated connection is closed.

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `sendEncodings` argument is used, and contains a read-only parameter other than `rid`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addTransceiver)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/addTransceiver)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md)
- [RTCPeerConnection.addTrack()](Web-API-RTCPeerConnection-addTrack--e62c53e13c.md) also creates transceivers
- [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) and [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
