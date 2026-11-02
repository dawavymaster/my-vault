---
title: 'MDN — RTCPeerConnection: pendingRemoteDescription property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/pendingRemoteDescription
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c920968b7bc34ce082be06a01b0dccdb673f23551d2fbc93a3ef66928fc4c2d2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — RTCPeerConnection: pendingRemoteDescription property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: currentLocalDescription property](Web-API-RTCPeerConnection-currentLocalDescription--ef02b81f6a.md) · [RTCPeerConnection: currentRemoteDescription property](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md) · [RTCPeerConnection: remoteDescription property](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md) · [RTCPeerConnection: setLocalDescription() method](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) · [RTCPeerConnection: setRemoteDescription() method](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/pendingRemoteDescription) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/pendingremotedescription/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/pendingremotedescription/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.pendingRemoteDescription`

## Reference text

The **`pendingRemoteDescription`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns an [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) object describing a pending configuration change for the remote end of the connection.

This does not describe the connection as it currently stands, but as it may exist in the near future.
Use [RTCPeerConnection.currentRemoteDescription](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md) or [RTCPeerConnection.remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md) to get the current session
description for the remote endpoint.
For details on the difference, see [Pending and current descriptions](Web-API-WebRTC_API-Connectivity--f0252c1622.md) in the WebRTC Connectivity page.

## Value

If a remote description change is in progress, this is an [RTCSessionDescription](Web-API-RTCSessionDescription--8137a821d5.md) describing the proposed configuration.
Otherwise, this returns `null`.

## Examples

This example looks at the `pendingRemoteDescription` to determine whether or not there's a description change being processed.

```js
const pc = new RTCPeerConnection();
// …
const sd = pc.pendingRemoteDescription;
if (sd) {
  // There's a description change underway!
} else {
  // No description change pending
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/pendingRemoteDescription)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/pendingRemoteDescription)

> [!NOTE]
> The addition of `pendingRemoteDescription` and [currentRemoteDescription](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md) to the WebRTC spec is relatively recent.
> In browsers which don't support them, only [remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md) is available.

## See also

- [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md),
  [RTCPeerConnection.currentRemoteDescription](Web-API-RTCPeerConnection-currentRemoteDescription--952c7ea1dd.md),
  [RTCPeerConnection.remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md)
- [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md),
  [RTCPeerConnection.localDescription](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/localDescription),
  [RTCPeerConnection.pendingLocalDescription](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/pendingLocalDescription),
  [RTCPeerConnection.currentLocalDescription](Web-API-RTCPeerConnection-currentLocalDescription--ef02b81f6a.md)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
