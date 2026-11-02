---
title: 'MDN — RTCPeerConnection: icecandidate event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/icecandidate_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dbc42399bc2e7a2e69e3c1036ef31f68e57847f43e0eb388640e6eb7c053c4dc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 584
---

# MDN — RTCPeerConnection: icecandidate event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/icecandidate_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/icecandidate_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcpeerconnection/icecandidate_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCPeerConnection.icecandidate_event`

## Reference text

An **`icecandidate`** event is sent to an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) when:

- An [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) has been identified and added to the local peer by a call to [RTCPeerConnection.setLocalDescription()](Web-API-RTCPeerConnection-setLocalDescription--412ee8150d.md),
- Every [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) correlated with a particular username fragment and password combination (a **generation**) has been so identified and added, and
- All ICE gathering on all transports is complete.

In the first two cases, the event handler should transmit the candidate to the remote peer over the signaling channel so the remote peer can add it to its set of remote candidates.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("icecandidate", (event) => { })

onicecandidate = (event) => { }
```

## Event type

An [RTCPeerConnectionIceEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/icecandidate_event)

## Description

There are three reasons why the `icecandidate` event is fired on an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

### Sharing a new candidate

The majority of `icecandidate` events are fired to indicate that a new candidate has been gathered. This candidate needs to be delivered to the remote peer over the signaling channel your code manages.

```js
rtcPeerConnection.onicecandidate = (event) => {
  if (event.candidate !== null) {
    sendCandidateToRemotePeer(event.candidate);
  } else {
    /* there are no more candidates coming during this negotiation */
  }
};
```

The remote peer, upon receiving the candidate, will add the candidate to its candidate pool by calling [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md), passing in the [candidate](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceEvent/candidate) string you have passed along using the signaling server.

### Indicating the end of a generation of candidates

When an ICE negotiation session runs out of candidates to propose for a given [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md), it has completed gathering for a **generation** of candidates. That this has occurred is indicated by an `icecandidate` event whose [candidate](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceEvent/candidate) string is empty (`""`).

You should deliver this to the remote peer just like any standard candidate, as described under [Sharing a new candidate](#sharing_a_new_candidate) above. This ensures that the remote peer is given the end-of-candidates notification as well. As you see in the code in the previous section, every candidate is sent to the other peer, including any that might have an empty candidate string. Only candidates for which the event's [candidate](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnectionIceEvent/candidate) property is `null` are not forwarded across the signaling connection.

The end-of-candidates indication is described in [section 9.3 of the Trickle ICE draft specification](https://datatracker.ietf.org/doc/html/draft-ietf-mmusic-trickle-ice-02#section-9.3) (note that the section number is subject to change as the specification goes through repeated drafts).

### Indicating that ICE gathering is complete

Once all ICE transports have finished gathering candidates and the value of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) object's [iceGatheringState](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) has made the transition to `complete`, an `icecandidate` event is sent with the value of `candidate` set to `null`.

This signal exists for backward compatibility purposes and does _not_ need to be delivered onward to the remote peer (which is why the code snippet above checks to see if `event.candidate` is `null` prior to sending the candidate along).

If you need to perform any special actions when there are no further candidates expected, you're much better off watching the ICE gathering state by watching for [icegatheringstatechange](Web-API-RTCPeerConnection-icegatheringstatechange_event--bc39ecde7f.md) events:

```js
pc.addEventListener("icegatheringstatechange", (ev) => {
  switch (pc.iceGatheringState) {
    case "new":
      /* gathering is either just starting or has been reset */
      break;
    case "gathering":
      /* gathering has begun or is ongoing */
      break;
    case "complete":
      /* gathering has ended */
      break;
  }
});
```

As you can see in this example, the `icegatheringstatechange` event lets you know when the value of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) property [iceGatheringState](Web-API-RTCPeerConnection-iceGatheringState--ca8c9c2749.md) has been updated. If that value is now `complete`, you know that ICE gathering has just ended.

This is a more reliable approach than looking at the individual ICE messages for one indicating that the ICE session is finished.

## Examples

This example creates a simple handler for the `icecandidate` event that uses a function called `sendMessage()` to create and send a reply to the remote peer through the signaling server.

First, an example using [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md):

```js
pc.addEventListener("icecandidate", (ev) => {
  if (ev.candidate !== null) {
    sendMessage({
      type: "new-ice-candidate",
      candidate: ev.candidate,
    });
  }
});
```

You can also set the `onicecandidate` event handler property directly:

```js
pc.onicecandidate = (ev) => {
  if (ev.candidate !== null) {
    sendMessage({
      type: "new-ice-candidate",
      candidate: ev.candidate,
    });
  }
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/icecandidate_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCPeerConnection/icecandidate_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md)
