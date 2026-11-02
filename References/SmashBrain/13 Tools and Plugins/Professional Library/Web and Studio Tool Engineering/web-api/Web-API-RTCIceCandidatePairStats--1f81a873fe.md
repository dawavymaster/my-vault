---
title: MDN — RTCIceCandidatePairStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b97842bfcf29c82a15857d7032eaee038c4beb0c978002c0278a031bfe92a818
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1047
---

# MDN — RTCIceCandidatePairStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [UDP (User Datagram Protocol)](../glossary/Glossary-UDP--b336a89648.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidatePairStats: availableOutgoingBitrate property](Web-API-RTCIceCandidatePairStats-availableOutgoingBitrate--d524f330a1.md) · [RTCIceCandidatePairStats: selected property](Web-API-RTCIceCandidatePairStats-selected--e90b81b099.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatepairstats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_candidate-pair`

## Reference text

The **`RTCIceCandidatePairStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) is used to report statistics that provide insight into the quality and performance of an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) while connected and configured as described by the specified pair of [ICE](../glossary/Glossary-ICE--30f30bdbea.md) candidates.

The statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find an entry with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/type) of `"candidate-pair"`.

## Instance properties

- [availableIncomingBitrate](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/availableIncomingBitrate) *[optional]* <!-- Not in BCD but is in spec IDL. -->
  - : A number representing the available inbound capacity of the network.
    This reports the total number of bits per second available for all of the candidate pair's incoming [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) streams.
    It does not take into account the size of the Internet Protocol (IP) overhead, nor any other transport layers such as [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) or [UDP](../glossary/Glossary-UDP--b336a89648.md).
- [availableOutgoingBitrate](Web-API-RTCIceCandidatePairStats-availableOutgoingBitrate--d524f330a1.md) *[optional]*
  - : A number representing the approximate available outbound capacity of the network.
    This reports the total number of bits per second available for all of the candidate pair's outgoing [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) streams.
    It does not take into account the size of the IP overhead, nor any other transport layers such as [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) or [UDP](../glossary/Glossary-UDP--b336a89648.md).
- [bytesDiscardedOnSend](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/bytesDiscardedOnSend) *[optional]* *[experimental]*
  - : An integer representing the total number of bytes discarded due to socket errors on this candidate pair.
- [bytesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/bytesReceived) *[optional]*
  - : An integer representing the total number of payload bytes received on this candidate pair.
- [bytesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/bytesSent) *[optional]*
  - : An integer representing the total number of payload bytes sent on this candidate pair (the total number of bytes sent excluding any headers, padding, or other protocol overhead).
- [consentRequestsSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/consentRequestsSent) *[optional]* *[experimental]*
  - : An integer representing the total number of [STUN](Web-API-WebRTC_API-Protocols--39587c685a.md) consent requests sent on this candidate pair.
- [currentRoundTripTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/currentRoundTripTime) *[optional]*
  - : A number representing the total time, in seconds, that elapsed between the most recently-sent STUN request and the response being received.
    This may be based upon requests that were involved in confirming permission to open the connection.
- [lastPacketReceivedTimestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/lastPacketReceivedTimestamp) *[optional]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) value indicating the time at which the last packet was received by the local peer from the remote peer for this candidate pair. Timestamps are not recorded for STUN packets.
- [lastPacketSentTimestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/lastPacketSentTimestamp) *[optional]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) value indicating the time at which the last packet was sent from the local peer to the remote peer for this candidate pair. Timestamps are not recorded for STUN packets.
- [localCandidateId](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/localCandidateId) *[optional]*
  - : A string representing the unique ID corresponding to the [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) from the data included in the [RTCIceCandidateStats](Web-API-RTCIceCandidateStats--babf4aeeab.md) object providing statistics for the candidate pair's local candidate.
- [nominated](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/nominated) *[optional]*
  - : A Boolean value which, if `true`, indicates that the candidate pair described by this object is one which has been proposed for use, and will be (or was) used if its priority is the highest among the nominated candidate pairs. See [RFC 5245](https://www.rfc-editor.org/rfc/rfc5245.html) for details.
- [packetsDiscardedOnSend](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/packetsDiscardedOnSend) *[optional]* *[experimental]*
  - : An integer representing the total number of packets discarded due to socket errors on this candidate pair.
- [packetsReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/packetsReceived) *[optional]* *[experimental]*
  - : An integer representing the total number of packets received on this candidate pair.
- [packetsSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/packetsSent) *[optional]* *[experimental]*
  - : An integer representing the total number of packets sent on this candidate pair.
- [remoteCandidateId](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/remoteCandidateId) *[optional]*
  - : A string containing a unique ID corresponding to the remote candidate from which data was taken to construct the `RTCIceCandidateStats` object describing the remote end of the connection.
- [requestsReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/requestsReceived) *[optional]*
  - : An integer representing the total number of connectivity check requests that have been received, including retransmissions. This value includes both connectivity checks and STUN consent checks.
- [requestsSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/requestsSent) *[optional]*
  - : An integer representing the total number of connectivity check requests that have been sent, _not_ including retransmissions.
- [responsesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/responsesReceived) *[optional]*
  - : An integer representing the total number of connectivity check responses that have been received.
- [responsesSent](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/responsesSent) *[optional]*
  - : An integer representing the total number of connectivity check responses that have been sent. This includes both connectivity check requests and STUN consent requests.
- [state](Web-API-RTCIceCandidatePairStats-state--0841d66833.md) *[optional]*
  - : A string which indicates the state of the connection between the two candidates.
- [totalRoundTripTime](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/totalRoundTripTime) *[optional]*
  - : A number indicating the total time, in seconds, that has elapsed between sending STUN requests and receiving responses to them, for all such requests made to date on this candidate pair.
    This includes both connectivity check and consent check requests. You can compute the average round trip time (RTT) by dividing this value by [responsesReceived](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/responsesReceived).
- [transportId](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/transportId) *[optional]*
  - : A string that uniquely identifies the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) that was inspected to obtain the transport-related statistics (as found in [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md)) used in generating this object.

### Common instance properties

The following properties are common to all WebRTC statistics objects.

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/type)
  - : A string with the value `"candidate-pair"`, indicating the type of statistics that the object contains.

### Deprecated properties

The following properties have been removed from the specification and should no longer be used.
You should update any existing code to avoid using them as soon as is practical.
Check the [compatibility table](#browser_compatibility) for details on which browsers support them and in which versions.

- [priority](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/priority) *[deprecated]* *[optional]* [Upstream template: non-standard_inline]
  - : An integer value indicating the candidate pair's priority.
- [readable](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/readable) *[deprecated]* *[optional]* [Upstream template: Non-standard_Inline]
  - : A Boolean value indicating whether or not data can be sent over the connection described by the candidate pair.
- [writable](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/writable) *[deprecated]* *[optional]* [Upstream template: Non-standard_Inline]
  - : A Boolean value indicating whether or not data can be received on the connection described by the candidate pair.

### Non-standard properties

- [selected](Web-API-RTCIceCandidatePairStats-selected--e90b81b099.md) [Upstream template: Non-standard_Inline] *[optional]*
  - : A Firefox-specific Boolean value which is `true` if the candidate pair described by this object is the one currently in use.
    The spec-compliant way to determine the selected candidate pair is to look for a stats object of type `transport`, which is an [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md) object.
    That object's [selectedCandidatePairId](https://developer.mozilla.org/en-US/docs/Web/API/RTCTransportStats/selectedCandidatePairId) property indicates whether or not the specified transport is the one being used.

## Usage notes

The currently-active ICE candidate pair—if any—can be obtained by calling the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) method [getSelectedCandidatePair()](Web-API-RTCIceTransport-getSelectedCandidatePair--dbfb5c9841.md), which returns an [RTCIceCandidatePair](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePair) object, or `null` if there isn't a pair selected.
The active candidate pair describes the current configuration of the two ends of the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

Any candidate pair that isn't the active pair of candidates for a transport gets deleted if the [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) performs an ICE restart, at which point the [state](Web-API-RTCIceTransport-state--d15517193b.md) of the ICE transport returns to `new` and negotiation starts once again.
For more information, see [ICE restart](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md).

## Example

This example computes the average time elapsed between connectivity checks.

```js
if (rtcStats && rtcStats.type === "candidate-pair") {
  let elapsed =
    (rtcStats.lastRequestTimestamp - rtcStats.firstRequestTimestamp) /
    rtcStats.requestsSent;

  console.log(`Average time between ICE connectivity checks: ${elapsed} ms.`);
}
```

The code begins by looking at `rtcStats` to see if its [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats/type) is `candidate-pair`.
If it is, then we know that `rtcStats` is in fact an `RTCIceCandidatePairStats` object.
We can then compute the average time elapsed between STUN connectivity checks and log that information.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidatePairStats)
