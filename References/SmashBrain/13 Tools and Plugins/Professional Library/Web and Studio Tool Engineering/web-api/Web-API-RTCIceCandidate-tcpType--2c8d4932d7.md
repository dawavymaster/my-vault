---
title: 'MDN — RTCIceCandidate: tcpType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/tcpType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d40f3317bce7e76fb78ccacfc5e7592fbccb21a6dbb1293235528023fcd4075
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — RTCIceCandidate: tcpType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UDP (User Datagram Protocol)](../glossary/Glossary-UDP--b336a89648.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: protocol property](Web-API-RTCIceCandidate-protocol--1f157ba44f.md) · [RTCIceCandidate: type property](Web-API-RTCIceCandidate-type--3578e4955b.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/tcpType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/tcptype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/tcptype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.tcpType`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`tcpType`** property is included on TCP candidates to provide additional details about the candidate type.

The `tcpType` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `tcpType` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line, if it's formatted properly.

## Value

If the [protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md) is "tcp", `tcpType` has one of the following values:

- `"active"`
  - : The transport will try to open an outbound connection but won't receive incoming connection requests.
- `"passive"`
  - : The transport will receive incoming connection requests but won't try to open an outbound connection.
- `"so"`
  - : The transport will try to open a connection simultaneously with its peer.

`tcpType` is `null` for [UDP](../glossary/Glossary-UDP--b336a89648.md) candidates.

## Examples

In this example, the candidate's [protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md)
and `tcpType` are used to adjust the user interface for simultaneous-open TCP candidates.

```js
if (candidate.protocol === "tcp" && candidate.tcpType === "so") {
  adjustForSimultaneousOpen(candidate);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/tcpType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/tcpType)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [RTCIceCandidate.protocol](Web-API-RTCIceCandidate-protocol--1f157ba44f.md)
- [RTCIceCandidate.type](Web-API-RTCIceCandidate-type--3578e4955b.md)
