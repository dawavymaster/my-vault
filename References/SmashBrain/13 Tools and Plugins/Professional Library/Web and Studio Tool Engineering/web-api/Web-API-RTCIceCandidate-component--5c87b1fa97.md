---
title: 'MDN — RTCIceCandidate: component property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/component
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de2b286f91344ea4c763f86a074e03b5be4960eebe98100576782e4e8cda3845
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 220
---

# MDN — RTCIceCandidate: component property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: foundation property](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md) · [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/component) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/component/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/component/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.component`

## Reference text

The read-only **`component`** property
on the [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) interface is a string which indicates whether
the candidate is an [RTP](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md) or
an RTCP candidate.

If a candidate represents both RTP and RTCP multiplexed together, it is reported as an
RTP candidate.

## Value

A string which is one of the following:

- `rtp`
  - : Identifies an ICE transport which is being used for the [Real-time Transport Protocol](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md) (RTP), or for RTP multiplexed with the RTP Control Protocol (RTCP). RTP is defined in [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html). This value corresponds to the component ID field in the `candidate` a-line with the value 1.
- `rtcp`
  - : Identifies an ICE transport being used for RTCP, which is defined in [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html). This value corresponds to the component ID 2.

## Usage notes

Consider this [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) attribute line (a-line):

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
```

This is an ICE candidate a-line, whose [foundation](Web-API-RTCIceCandidate-foundation--66b4ed52ee.md)
is 4234997325. The next field on the a-line, `"1"`, is the
component ID. A value of `"1"` indicates RTP, which is recorded in the
`component` property as `"rtp"`. If this value were instead
`"2"`, the a-line would be describing an RTCP candidate, and
`component` would be `"rtcp"`.

## Examples

This code snippet examines a candidate's component type and dispatches the candidate to
different handlers depending on the value.

```js
if (candidate.component === "rtp") {
  handleRTPCandidate(candidate);
} else if (candidate.component === "rtcp") {
  handleRTCPCandidate(candidate);
} else {
  handleUnknownCandidate(candidate);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/component)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/component)
