---
title: 'MDN — RTCPeerConnection: getSenders() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getSenders
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 98292d4472335be29de74ebb45963cebbe5e62c7d488114e90db71de43d5046d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — RTCPeerConnection: getSenders() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [MediaStreamTrack: enabled property](Web-API-MediaStreamTrack-enabled--c0f12ea2cb.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [RTCRtpTransceiver: currentDirection property](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getSenders) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/getsenders/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/getsenders/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.getSenders`

## Reference text

The **`getSenders()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns an array of [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) objects, each of which represents the RTP sender responsible for transmitting one track's data.
A sender object provides methods and properties for examining and controlling the encoding and transmission of the track's data.

## Syntax

```js-nolint
getSenders()
```

### Parameters

None.

### Return value

An array of [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) objects, one for each track on the connection.
The array is empty if there are no RTP senders on the connection.

The order of the returned `RTCRtpSender` instances is not defined by the specification, and may change from one call to `getSenders()` to the next.

The array does not include senders associated with transceivers that have been [stopped](Web-API-RTCRtpTransceiver-currentDirection--3d15872182.md) (following offer/answer).

## Example

In this example, a `setMuting()` function is shown.
This function takes as input an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), `pc`, and a Boolean, `muting`.
The function gets the list of the peer connection's senders and iterates over every sender, setting the corresponding media track's [enabled](Web-API-MediaStreamTrack-enabled--c0f12ea2cb.md) to the inverse of the specified `muting`.

```js
function setMuting(pc, muting) {
  let senderList = pc.getSenders();

  senderList.forEach((sender) => {
    sender.track.enabled = !muting;
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getSenders)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/getSenders)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
