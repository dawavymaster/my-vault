---
title: 'MDN — RTCPeerConnection: signalingState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cab2fea79cb0000186bef2c435289e5e623adda51afed7252a8fbd219ca97da4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — RTCPeerConnection: signalingState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createAnswer() method](Web-API-RTCPeerConnection-createAnswer--cb4e8eaf38.md) · [RTCPeerConnection: createOffer() method](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) · [RTCPeerConnection: remoteDescription property](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md) · [RTCPeerConnection: setLocalDescription() method](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) · [RTCPeerConnection: setRemoteDescription() method](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/signalingstate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/signalingstate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.signalingState`

## Reference text

The **`signalingState`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a string value describing the state of the signaling process on the local end of the connection while connecting or reconnecting to another peer.
See [Signaling](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md) in our WebRTC session lifetime page.

Because the signaling process is a state machine, being able to verify that your code is in the expected state when messages arrive can help avoid unexpected and avoidable failures.
For example, if you receive an answer while the `signalingState` isn't `"have-local-offer"`, you know that something is wrong, since you should only receive answers after creating an offer but before an answer has been received and passed into [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md). Your code will be more reliable if you watch for mismatched states like this and handle them gracefully.

This value may also be useful during debugging, for example.

In addition, when the value of this property changes, a [signalingstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingstatechange_event) event is sent to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) instance.

## Value

The allowed string values are:

- `stable`
  - : There is no ongoing exchange of offer and answer underway.
    This may mean that the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) object is new, in which case both the [localDescription](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/localDescription) and [remoteDescription](Web-API-RTCPeerConnection-remoteDescription--742a20b300.md) are `null`;
    it may also mean that negotiation is complete and a connection has been established.
- `have-local-offer`
  - : The local peer has called [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md), passing in SDP representing an offer (usually created by calling [RTCPeerConnection.createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md)), and the offer has been applied successfully.
- `have-remote-offer`
  - : The remote peer has created an offer and used the signaling server to deliver it to the local peer, which has set the offer as the remote description by calling [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md).
- `have-local-pranswer`
  - : The offer sent by the remote peer has been applied and an answer has been created (usually by calling [RTCPeerConnection.createAnswer()](Web-API-RTCPeerConnection-createAnswer--cb4e8eaf38.md)) and applied by calling [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md).
    This provisional answer describes the supported media formats and so forth, but may not have a complete set of ICE candidates included.
    Further candidates will be delivered separately later.
- `have-remote-pranswer`
  - : A provisional answer has been received and successfully applied in response to an offer previously sent and established by calling `setLocalDescription()`.
- `closed`
  - : The [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) has been closed.

## Examples

```js
const pc = new RTCPeerConnection(configuration);
const state = pc.signalingState;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingState)

## See also

- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [signalingstatechange](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/signalingstatechange_event)
- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
