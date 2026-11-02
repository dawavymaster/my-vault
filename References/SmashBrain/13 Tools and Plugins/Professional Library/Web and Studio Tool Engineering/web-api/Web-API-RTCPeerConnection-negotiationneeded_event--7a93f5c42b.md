---
title: 'MDN — RTCPeerConnection: negotiationneeded event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/negotiationneeded_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 43a1bf1378cf1ff6fd9080ebcc7774147f1d49e0bb765ec23a252727ddd509d8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 318
---

# MDN — RTCPeerConnection: negotiationneeded event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: setLocalDescription() method](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md) · [RTCPeerConnection: setRemoteDescription() method](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/negotiationneeded_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/negotiationneeded_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/negotiationneeded_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCPeerConnection.negotiationneeded_event`

## Reference text

A **`negotiationneeded`** event is sent to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) when negotiation of the connection through the signaling channel is required.
This occurs both during the initial setup of the connection and any time a change to the communication environment requires reconfiguring the connection.

The `negotiationneeded` event is first dispatched to the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) when media is first added to the connection. This starts the process of [ICE](../glossary/Glossary-ICE--30f30bdbea.md) negotiation by instructing your code to begin exchanging ICE candidates through the signaling server. See [Signaling transaction flow](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md) for a description of the signaling process that begins with a `negotiationneeded` event.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("negotiationneeded", (event) => { })

onnegotiationneeded = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

In this example, we use [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to create an event handler for `negotiationneeded`. Its role is to create an [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) offer and send it through the signaling channel to the remote peer.

```js
pc.addEventListener("negotiationneeded", (ev) => {
  pc.createOffer()
    .then((offer) => pc.setLocalDescription(offer))
    .then(() =>
      sendSignalingMessage({
        type: "video-offer",
        sdp: pc.localDescription,
      }),
    )
    .catch((err) => {
      // handle error
    });
});
```

After creating the offer, the local end is configured by calling [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md); then a signaling message is created and sent to the remote peer through the signaling server, to share that offer with the other peer. The other peer should recognize this message and follow up by creating its own [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), setting the remote description with [setRemoteDescription()](Web-API-RTCPeerConnection-setRemoteDescription--218d180d81.md), and then creating an answer to send back to the offering peer.

You can also set an event handler for the `negotiationneeded` event by assigning the event handler function to the `onnegotiationneeded` property:

```js
pc.onnegotiationneeded = (ev) => {
  pc.createOffer()
    .then((offer) => pc.setLocalDescription(offer))
    .then(() =>
      sendSignalingMessage({
        type: "video-offer",
        sdp: pc.localDescription,
      }),
    )
    .catch((err) => {
      // handle error
    });
};
```

For a more detailed example, see [Starting negotiation](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/negotiationneeded_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/negotiationneeded_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
