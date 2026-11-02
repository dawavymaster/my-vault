---
title: 'MDN — RTCPeerConnection: canTrickleIceCandidates property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/canTrickleIceCandidates
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6682e33dca5276b879cd347d2d77fbbb4057ebf0949299126929a3dfcd494f01
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — RTCPeerConnection: canTrickleIceCandidates property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) · [RTCPeerConnection: iceGatheringState property](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) · [RTCPeerConnection: setRemoteDescription() method](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/canTrickleIceCandidates) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/cantrickleicecandidates/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/cantrickleicecandidates/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCPeerConnection.canTrickleIceCandidates`

## Reference text

The **`canTrickleIceCandidates`** read-only property of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) interface returns a boolean value which indicates whether or not the remote peer can accept [trickled ICE candidates](https://datatracker.ietf.org/doc/html/draft-ietf-mmusic-trickle-ice).

**ICE trickling** is the process of continuing to send candidates after the initial offer or answer has already been sent to the other peer.

This property is only set after having called [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md). Ideally, your signaling protocol provides a way to detect trickling support, so that you don't need to rely on this property.
A WebRTC browser will always support trickle ICE. If trickling isn't supported, or you aren't able to tell, you can check for a falsy value for this property and then wait until the value of [iceGatheringState](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) changes to `"completed"` before creating and sending the initial offer.
That way, the offer contains all of the candidates.

## Value

A boolean value that is `true` if the remote peer can accept trickled ICE candidates and `false` if it cannot.
If no remote peer has been established, this value is `null`.

> [!NOTE]
> This property's value is determined once the local peer has called [RTCPeerConnection.setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md);
> the provided description is used by the ICE agent to determine whether or not the remote peer supports trickled ICE candidates.

## Examples

```js
const pc = new RTCPeerConnection();

function waitToCompleteIceGathering(pc) {
  return new Promise((resolve) => {
    pc.addEventListener(
      "icegatheringstatechange",
      (e) =>
        e.target.iceGatheringState === "complete" &&
        resolve(pc.localDescription),
    );
  });
}

// The following code might be used to handle an offer from a peer when
// it isn't known whether it supports trickle ICE.
async function newPeer(remoteOffer) {
  await pc.setRemoteDescription(remoteOffer);
  const offer = await pc.createOffer();
  await pc.setLocalDescription(offer);
  if (pc.canTrickleIceCandidates) return pc.localDescription;
  const answer = await waitToCompleteIceGathering(pc);
  sendAnswerToPeer(answer); // To peer via signaling channel
}
// Handle error with try/catch

pc.addEventListener(
  "icecandidate",
  (e) => pc.canTrickleIceCandidates && sendCandidateToPeer(e.candidate),
);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/canTrickleIceCandidates)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/canTrickleIceCandidates)

## See also

- [WebRTC](Web-API-WebRTC_API--69874c4967.md)
- [RTCPeerConnection.addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
