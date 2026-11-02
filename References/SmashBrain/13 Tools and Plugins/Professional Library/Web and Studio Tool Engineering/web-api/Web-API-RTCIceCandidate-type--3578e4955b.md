---
title: 'MDN — RTCIceCandidate: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 247b84357c445cfe65c16db50a1a2c8527cfff7c39a26e30d04b26f84b3883ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 321
---

# MDN — RTCIceCandidate: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: candidate property](Web-API-RTCIceCandidate-candidate--4c2cff5816.md) · [RTCIceCandidate: tcpType property](Web-API-RTCIceCandidate-tcpType--2c8d4932d7.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.type`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`type`** specifies the type of candidate the object represents.

The `type` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `type` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line (the `cand-type` field), if it's formatted properly.

## Value

A string whose value is one of those defined below. These candidate types are listed in order of priority; the higher in the list they are, the more efficient they are.

- `host`
  - : The candidate is a host candidate, whose IP address as specified in the [RTCIceCandidate.address](Web-API-RTCIceCandidate-address--4782440c74.md) property is in fact the true address of the remote peer.
- `srflx`
  - : The candidate is a server reflexive candidate; the `ip` and port
    are a binding allocated by a NAT for an agent when it sent a
    packet through the NAT to a server. They can be learned by the [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) server and [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server to represent the candidate's peer anonymously.
- `prflx`
  - : The candidate is a peer reflexive candidate; the `ip` and port
    are a binding allocated by a NAT when it sent a STUN request to represent the candidate's peer anonymously.
- `relay`
  - : The candidate is a relay candidate, obtained from a [TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server. The relay candidate's IP address is an address the TURN server uses to forward the media between the two peers.

If `type` is `null`, that information was missing from the
[candidate](Web-API-RTCIceCandidate-candidate--4c2cff5816.md)'s a-line, which will cause
[RTCPeerConnection.addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) to throw an
`OperationError` exception.

## Examples

In this example, the candidate's `type` is used to
present a modified user interface for host candidates (those where the
[ip](Web-API-RTCIceCandidate-address--4782440c74.md) refers directly to the remote peer, rather than
an intermediary).

```js
if (candidate.type === "host") {
  showHostControls();
} else {
  hideHostControls();
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/type)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [RTCIceCandidate.tcpType](Web-API-RTCIceCandidate-tcpType--2c8d4932d7.md)
