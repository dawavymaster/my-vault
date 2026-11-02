---
title: 'MDN — RTCPeerConnection: remoteDescription property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/remoteDescription
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 32a78897369702508c674373499ff060dbbd9ffd3ecdc799ba5827a55140564e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 154
---

# MDN — RTCPeerConnection: remoteDescription property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: currentLocalDescription property](Web-API-RTCPeerConnection-currentLocalDescription--ef02b81f6a.md) · [RTCPeerConnection: currentRemoteDescription property](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md) · [RTCPeerConnection: pendingRemoteDescription property](Web-API-RTCPeerConnection-pendingRemoteDescription--1e32b2db8c.md) · [RTCPeerConnection: setLocalDescription() method](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) · [RTCPeerConnection: setRemoteDescription() method](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/remoteDescription) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/remotedescription/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/remotedescription/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.remoteDescription`

## Reference text

The **`remoteDescription`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) describing the session (which includes configuration and media information) for the remote end of the connection.
If this hasn't been set yet, this is `null`.

The returned value typically reflects a remote description which has been received over the signaling server (as either an offer or an answer) and then put into effect by your code calling [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md) in response.

## Value

On a more fundamental level, the returned value is the value of [RTCPeerConnection.pendingRemoteDescription](Web-API-RTCPeerConnection-pendingRemoteDescription--1e32b2db8c.md) if that property isn't
`null`;
otherwise, the value of [RTCPeerConnection.currentRemoteDescription](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md) is returned.
See [Pending and current descriptions](Web-API-WebRTC_API-Connectivity--f0252c1622.md) in the WebRTC Connectivity page for details on this algorithm and why it's used.

## Example

This example looks at the `remoteDescription` and displays an alert containing the [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) object's `type` and `sdp` fields.

```js
const pc = new RTCPeerConnection();
// …
const sd = pc.remoteDescription;
if (sd) {
  alert(`Remote session: type='${sd.type}'; sdp description='${sd.sdp}'`);
} else {
  alert("No remote session yet.");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/remoteDescription)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/remoteDescription)

## See also

- [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md), [RTCPeerConnection.pendingRemoteDescription](Web-API-RTCPeerConnection-pendingRemoteDescription--1e32b2db8c.md), [RTCPeerConnection.currentRemoteDescription](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md)
- [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md), [RTCPeerConnection.pendingLocalDescription](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/pendingLocalDescription), [RTCPeerConnection.currentLocalDescription](Web-API-RTCPeerConnection-currentLocalDescription--ef02b81f6a.md), [RTCPeerConnection.localDescription](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/localDescription)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
