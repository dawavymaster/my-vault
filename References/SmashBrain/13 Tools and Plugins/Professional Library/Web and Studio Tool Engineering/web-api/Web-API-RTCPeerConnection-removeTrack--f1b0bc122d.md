---
title: 'MDN — RTCPeerConnection: removeTrack() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/removeTrack
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4bd921440783339c21f60164b9d8c5a818f1d31a7a00d20ba04f68cf1679748
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 168
---

# MDN — RTCPeerConnection: removeTrack() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getSenders() method](Web-API-RTCPeerConnection-getSenders--4ea4448812.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) · [RTCPeerConnection: signalingState property](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/removeTrack) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/removetrack/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/removetrack/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCPeerConnection.removeTrack`

## Reference text

The **`removeTrack()`** method of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface tells the local end of the connection to stop sending media from the specified track, without actually removing the corresponding [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) from the list of senders as reported by [RTCPeerConnection.getSenders()](Web-API-RTCPeerConnection-getSenders--4ea4448812.md).
If the track is already stopped, or is not in the connection's senders list, this method has no effect.

If the connection has already been negotiated ([signalingState](Web-API-RTCPeerConnection-signalingState--91e2a3da49.md) is set to `"stable"`), it is marked as needing to be negotiated again; the remote peer won't experience the change until this negotiation occurs.
A [negotiationneeded](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) event is sent to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) to let the local end know this negotiation must occur.

## Syntax

```js-nolint
removeTrack(sender)
```

### Parameters

- `sender`
  - : A [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) specifying the sender to remove from the connection.

### Return value

`undefined`.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the connection is not open.

## Example

This example adds a video track to a connection and sets up a listener on a close button which removes the track when the user clicks the button.

```js
let pc;
let sender;
navigator.getUserMedia({ video: true }, (stream) => {
  pc = new RTCPeerConnection();
  const [track] = stream.getVideoTracks();
  sender = pc.addTrack(track, stream);
});

document.getElementById("closeButton").addEventListener("click", (event) => {
  pc.removeTrack(sender);
  pc.close();
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/removeTrack)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/removeTrack)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
