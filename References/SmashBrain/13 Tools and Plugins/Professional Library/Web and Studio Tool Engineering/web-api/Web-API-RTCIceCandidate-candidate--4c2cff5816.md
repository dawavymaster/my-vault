---
title: 'MDN — RTCIceCandidate: candidate property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/candidate
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 17b4c2f3d7d9bb44870856cc27c1b45b7c57521d0a52a17a9d97824193aa97fb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 283
---

# MDN — RTCIceCandidate: candidate property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: component property](Web-API-RTCIceCandidate-component--5c87b1fa97.md) · [RTCIceCandidate: foundation property](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md) · [RTCIceCandidate: port property](Web-API-RTCIceCandidate-port--ca6f1aa245.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/candidate) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/candidate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/candidate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.candidate`

## Reference text

The read-only property **`candidate`** on the [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) interface returns a string describing the candidate in detail.
Most of the other properties of `RTCIceCandidate` are actually extracted from this string.

This property can be configured using the `candidate` property of the object passed into the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor or [RTCPeerConnection.addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md).

## Value

A string describing the properties of the candidate, taken directly from the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) attribute `"candidate"`.
The candidate string specifies the network connectivity information for the candidate.
If the `candidate` is an empty string (`""`), the end of the candidate list has been reached; this candidate is known as the "end-of-candidates" marker.

The syntax of the candidate string is described in [RFC 5245](https://www.rfc-editor.org/rfc/rfc5245.html). For an a-line (attribute line) that looks like this:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
```

the corresponding `candidate` string's value will be: `"candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host"`.

The [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) always prefers candidates with the highest
[priority](Web-API-RTCIceCandidate-priority--6aa22a8297.md), all else being equal. In the
example above, the priority is `2043278322`. The attributes are all separated
by a single space character, and are in a specific order. The complete list of
attributes for this example candidate is:

- [foundation](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md) = 4234997325
- [component](Web-API-RTCIceCandidate-component--5c87b1fa97.md) = `"rtp"` (the number 1 is encoded to this string; 2 becomes `"rtcp"`)
- [protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md) = `"udp"`
- [priority](Web-API-RTCIceCandidate-priority--6aa22a8297.md) = 2043278322
- [ip](Web-API-RTCIceCandidate-address--4782440c74.md) = `"192.0.2.172"`
- [port](Web-API-RTCIceCandidate-port--ca6f1aa245.md) = 44323
- [type](Web-API-RTCIceCandidate-type--3578e4955b.md) = `"host"`

## Examples

In this example, we see a function which receives as input an SDP string containing an
ICE candidate received from the remote peer during the signaling process.

```js
function handleNewIceCandidate(candidateSDP) {
  const candidateObj = new RTCIceCandidate(candidateSDP);

  myPeerConnection
    .addIceCandidate(candidateObj)
    .catch({/* handle the error thrown by addIceCandidate() */});
}
```

The `handleNewIceCandidate()` function shown here passes the received
candidate's SDP text into [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) to receive an [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) object in return,
which represents the candidate.

The new candidate is then passed into [RTCPeerConnection.addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) to add the candidate to the list of
candidates for WebRTC to consider using for the connection being established.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/candidate)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/candidate)
