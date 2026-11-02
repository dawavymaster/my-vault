---
title: MDN — RTCIceCandidate
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e97f3cf57c2816d640d405068c95db157ca8ee0e1737c70b5a8a71a6734ba8af
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 599
---

# MDN — RTCIceCandidate

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: candidate property](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) · [RTCIceCandidate: component property](Web-API-RTCIceCandidate-component--5c87b1fa97.md) · [RTCIceCandidate: foundation property](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCIceCandidate`

## Reference text

The **`RTCIceCandidate`** interface—part of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md)—represents a candidate Interactive Connectivity Establishment ([ICE](../glossary/Glossary-ICE--30f30bdbea.md)) configuration which may be used to establish an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

An ICE candidate describes the protocols and routing needed for WebRTC to be able to communicate with a remote device. When starting a WebRTC peer connection, typically a number of candidates are proposed by each end of the connection, until they mutually agree upon one which describes the connection they decide will be best. WebRTC then uses that candidate's details to initiate the connection.

For details on how the ICE process works, see [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md). The article [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md) provides additional useful details.

## Constructor

- [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md)
  - : Creates an `RTCIceCandidate` object to represent a single ICE candidate, optionally configured based on a configuration object.

    > [!NOTE]
    > For backwards compatibility, the constructor also accepts as input a string containing the value of the [candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) property instead of the configuration object.

## Instance properties

- [address](Web-API-RTCIceCandidate-address--4782440c74.md) *[read-only]*
  - : A string containing the IP address of the candidate.
- [candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) *[read-only]*
  - : A string representing the transport address for the candidate that can be used for connectivity checks. The format of this address is a `candidate-attribute` as defined in [RFC 5245](https://www.rfc-editor.org/rfc/rfc5245.html). This string is empty (`""`) if the `RTCIceCandidate` is an "end of candidates" indicator.
- [component](Web-API-RTCIceCandidate-component--5c87b1fa97.md) *[read-only]*
  - : A string which indicates whether the candidate is an RTP or an RTCP candidate; its value is either `rtp` or `rtcp`, and is derived from the `"component-id"` field in the `candidate` a-line string.
- [foundation](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md) *[read-only]*
  - : Returns a string containing a unique identifier that is the same for any candidates of the same type, share the same base (the address from which the ICE agent sent the candidate), and come from the same [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) server. This is used to help optimize ICE performance while prioritizing and correlating candidates that appear on multiple [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) objects.
- [port](Web-API-RTCIceCandidate-port--ca6f1aa245.md) *[read-only]*
  - : An integer value indicating the candidate's port number.
- [priority](Web-API-RTCIceCandidate-priority--6aa22a8297.md) *[read-only]*
  - : A long integer value indicating the candidate's priority.
- [protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md) *[read-only]*
  - : A string indicating whether the candidate's protocol is `"tcp"` or `"udp"`.
- [relatedAddress](Web-API-RTCIceCandidate-relatedAddress--6a89c9101e.md) *[read-only]*
  - : If the candidate is derived from another candidate, `relatedAddress` is a string containing that host candidate's IP address. For host candidates, this value is `null`.
- [relatedPort](Web-API-RTCIceCandidate-relatedPort--3eb3f45b35.md) *[read-only]*
  - : For a candidate that is derived from another, such as a relay or reflexive candidate, the `relatedPort` is a number indicating the port number of the candidate from which this candidate is derived. For host candidates, the `relatedPort` property is `null`.
- [sdpMid](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMid) *[read-only]*
  - : A string specifying the candidate's media stream identification tag which uniquely identifies the media stream within the component with which the candidate is associated, or `null` if no such association exists.
- [sdpMLineIndex](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/sdpMLineIndex) *[read-only]*
  - : If not `null`, `sdpMLineIndex` indicates the zero-based index number of the media description (as defined in [RFC 4566](https://datatracker.ietf.org/doc/html/rfc4566)) in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) with which the candidate is associated.
- [tcpType](Web-API-RTCIceCandidate-tcpType--2c8d4932d7.md) *[read-only]*
  - : If `protocol` is `"tcp"`, `tcpType` represents the type of TCP candidate. Otherwise, `tcpType` is `null`.
- [type](Web-API-RTCIceCandidate-type--3578e4955b.md) *[read-only]*
  - : A string indicating the type of candidate as one of the strings listed on [`RTCIceCandidate.type`](Web-API-RTCIceCandidate-type--3578e4955b.md).
- [usernameFragment](Web-API-RTCIceCandidate-usernameFragment--93f822194d.md) *[read-only]*
  - : A string containing a randomly-generated username fragment ("ice-ufrag") which ICE uses for message integrity along with a randomly-generated password ("ice-pwd"). You can use this string to verify generations of ICE generation; each generation of the same ICE process will use the same `usernameFragment`, even across ICE restarts.

## Instance methods

- [toJSON()](Web-API-RTCIceCandidate-toJSON--22c085578e.md)
  - : Returns a JSON-serializable plain object representing the `RTCIceCandidate` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

For examples, see the article [Signaling and video calling](Web-API-WebRTC_API-Signaling_and_video_calling--6fe5a2c1cc.md), which demonstrates the entire process.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate)
