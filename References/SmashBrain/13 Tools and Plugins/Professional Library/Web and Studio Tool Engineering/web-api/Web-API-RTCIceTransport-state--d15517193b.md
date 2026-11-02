---
title: 'MDN — RTCIceTransport: state property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/state
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 39ce64e30ff46f0f1ddf13f986b15b7fc71a9470b8a6c35182b5a28b02f26b8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 686
---

# MDN — RTCIceTransport: state property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCIceTransport: gatheringState property](Web-API-RTCIceTransport-gatheringState--3f1dc0cd93.md) · [RTCPeerConnection: connectionState property](Web-API-RTCPeerConnection-connectionState--538346f75f.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/state) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/state/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicetransport/state/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceTransport.state`

## Reference text

The **`state`** read-only property of the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) interface returns the current state of the ICE transport, so you can determine the state of ICE gathering in which the ICE agent currently is operating.

This differs from the [gatheringState](Web-API-RTCIceTransport-gatheringState--3f1dc0cd93.md), which only indicates whether or not ICE gathering is currently underway.
It also differs from [RTCPeerConnection.connectionState](Web-API-RTCPeerConnection-connectionState--538346f75f.md), which aggregates the states across every [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) used by every [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) and every [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) on the entire connection.

## Value

A string whose value is one of the following:

- `"new"`
  - : The [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) is currently gathering local candidates, or is waiting for the remote device to begin to transmit the remote candidates, or both. In this state, checking of candidates to look for those which might be acceptable has not yet begun.
- `"checking"`
  - : At least one remote candidate has been received, and the `RTCIceTransport` has begun examining pairings of remote and local candidates in order to attempt to identify viable pairs that could be used to establish a connection. Keep in mind that gathering of local candidates may still be underway, and, similarly, the remote device also may still be gathering candidates of its own.
- `"connected"`
  - : A viable candidate pair has been found and selected, and the `RTCIceTransport` has connected the two peers together using that pair. However, there are still candidates pairings to consider, and there may still be gathering underway on one or both of the two devices.

    The transport may revert from the `"connected"` state to the `"checking"` state if either peer decides to cancel consent to use the selected candidate pair, and may revert to `"disconnected"` if there are no candidates left to check but one or both clients are still gathering candidates.

- `"completed"`
  - : The transport has finished gathering local candidates and has received a notification from the remote peer that no more candidates will be sent. In addition, all candidate pairs have been considered and a pair has been selected for use. If consent checks fail on all successful candidate pairs, the transport state will change to `"failed"`.
- `"disconnected"`
  - : The ICE agent has determined that connectivity has been lost for this [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md). This is not a failure state (that's `"failed"`). A value of `"disconnected"` means that a transient issue has occurred that has broken the connection, but that should resolve itself automatically without your code having to take any action. See [The disconnected state](#the_disconnected_state) for additional details.
- `"failed"`
  - : The `RTCIceTransport` has finished the gathering process, has received the "no more candidates" notification from the remote peer, and has finished checking pairs of candidates, without successfully finding a pair that is both valid and for which consent can be obtained. _This is a terminal state, indicating that the connection cannot be achieved or maintained._
- `"closed"`
  - : The transport has shut down and is no longer responding to STUN requests.

## Usage notes

If an ICE restart occurs, the candidate gathering and connectivity check process is started over again; this will cause a transition from the `"connected"` state if the restart occurred while the state was `"completed"`. If the restart occurred during a transient `"disconnected"` state, the state transitions to `"checking"`

### The disconnected state

`"disconnected"` is a transient state that occurs when the connection between the two peers fails in a manner that the WebRTC infrastructure can automatically correct once the connection is available again. It is _not_ a failure state. Instead, you can think of `"disconnected"` as being similar to `"checking"` but with the added information that the connection had been working but at the moment is not.

Every [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) and platform may have its own scenarios that can trigger the `"disconnected"` state. Possible causes include:

- The network interface being used by the connection has gone offline.
- [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) requests being sent to the remote device have gone unanswered repeatedly.

The `"disconnected"` state can also occur when the transport has finished checking all existing candidate pairs and has not found a pair that will work—or a valid pair was found but rejected due to consent to use the pair being denied. In this scenario, the transport is still continuing to gather candidates, and/or to wait for candidates to be sent by the remote peer.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/state)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceTransport/state)
