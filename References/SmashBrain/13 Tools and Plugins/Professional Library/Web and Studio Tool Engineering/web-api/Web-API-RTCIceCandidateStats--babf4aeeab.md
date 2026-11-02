---
title: MDN — RTCIceCandidateStats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2a13766ada381a11202febfa98b1b256f177d7beac217d90e60b4e40b19a9db0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 360
---

# MDN — RTCIceCandidateStats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: foundation property](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md) · [RTCIceCandidate: port property](Web-API-RTCIceCandidate-port--ca6f1aa245.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatestats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidatestats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCStatsReport.type_local-candidate`

## Reference text

The **`RTCIceCandidateStats`** dictionary of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) is used to report statistics related to an [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md).

The statistics can be obtained by iterating the [RTCStatsReport](Web-API-RTCStatsReport--2f11e0381d.md) returned by [RTCPeerConnection.getStats()](Web-API-RTCPeerConnection-getStats--83ea9a3efe.md) until you find a report with the [`type`](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/type) of `local-candidate`.

## Instance properties

- [address](Web-API-RTCIceCandidateStats-address--441070308d.md) *[optional]*
  - : A string containing the address of the candidate. This value may be an IPv4 address, an IPv6 address, or a fully-qualified domain name. This property was previously named `ip` and only accepted IP addresses.
    Corresponds to [RTCIceCandidate.address](Web-API-RTCIceCandidate-address--4782440c74.md).
- [candidateType](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/candidateType)
  - : A string matching one of the values in [`RTCIceCandidate.type`](Web-API-RTCIceCandidate-type--3578e4955b.md), indicating what kind of candidate the object provides statistics for.
- [deleted](Web-API-RTCIceCandidateStats-deleted--f290ba1a6c.md)
  - : A boolean indicating whether or not the candidate has been deleted or released.
- [foundation](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/foundation) *[optional]* *[experimental]*
  - : A string that uniquely identifies the candidate across multiple transports.
    Corresponds to [RTCIceCandidate.foundation](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md).
- [port](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/port) *[optional]*
  - : The network port number used by the candidate.
    Corresponds to [RTCIceCandidate.port](Web-API-RTCIceCandidate-port--ca6f1aa245.md).
- [priority](Web-API-RTCIceCandidateStats-priority--493205a1e9.md) *[optional]*
  - : The candidate's priority.
    Corresponds to [RTCIceCandidate.priority](Web-API-RTCIceCandidate-priority--6aa22a8297.md).
- [protocol](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/protocol) *[optional]*
  - : A string specifying the protocol (`tcp` or `udp`) used to transmit data on the `port`.
    Corresponds to [RTCIceCandidate.protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md).
- [relayProtocol](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/relayProtocol)
  - : A string specifying the protocol being used by a local [ICE](../glossary/Glossary-ICE--30f30bdbea.md) candidate to communicate with the [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server.
- [transportId](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/transportId)
  - : A string uniquely identifying the transport object that was inspected in order to obtain the [RTCTransportStats](Web-API-RTCTransportStats--8fa4f5b189.md) associated with the candidate corresponding to these statistics.
- [url](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/url) *[optional]*
  - : A string specifying the URL of the [ICE](../glossary/Glossary-ICE--30f30bdbea.md) server from which the described candidate was obtained. This property is _only_ available for local candidates.
- [usernameFragment](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/usernameFragment) *[optional]* *[experimental]*
  - : A string containing the ICE username fragment ("ice-ufrag").
    Corresponds to [RTCIceCandidate.usernameFragment](Web-API-RTCIceCandidate-usernameFragment--93f822194d.md).

### Common instance properties

The following properties are common to all WebRTC statistics objects.

<!-- RTCStats -->

- [id](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/id)
  - : A string that uniquely identifies the object that is being monitored to produce this set of statistics.
- [timestamp](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/timestamp)
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) object indicating the time at which the sample was taken for this statistics object.
- [type](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats/type)
  - : A string with the value `"local-candidate"`, indicating the type of statistics that the object contains.

## Examples

Given a variable `myPeerConnection`, which is an instance of [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md), the code below uses `await` to wait for the statistics report, and then iterates it using `RTCStatsReport.forEach()`.
It then filters the dictionaries for just those reports that have the type of `local-candidate` and logs the result.

```js
const stats = await myPeerConnection.getStats();

stats.forEach((report) => {
  if (report.type === "local-candidate") {
    // Log the ICE candidate information
    console.log(report);
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidateStats)
