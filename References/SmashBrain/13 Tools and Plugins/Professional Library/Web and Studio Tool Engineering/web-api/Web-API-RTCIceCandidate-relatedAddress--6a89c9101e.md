---
title: 'MDN — RTCIceCandidate: relatedAddress property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedAddress
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8e5437958cd48d94c810fa17d471f310aa50dc6c9051f515aa2f971f611611d7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 381
---

# MDN — RTCIceCandidate: relatedAddress property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: port property](Web-API-RTCIceCandidate-port--ca6f1aa245.md) · [RTCIceCandidate: relatedPort property](Web-API-RTCIceCandidate-relatedPort--3eb3f45b35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedAddress) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/relatedaddress/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/relatedaddress/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.relatedAddress`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`relatedAddress`** property is a string indicating the **related address** of a relay or reflexive candidate.

If the candidate is a host candidate (that is, its [address](Web-API-RTCIceCandidate-address--4782440c74.md) is in fact the real IP address of the remote peer), `relatedAddress` is `null`.

The `relatedAddress` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `relatedAddress` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line if it's formatted properly(the `rel-address` field).

The related address and port ([relatedPort](Web-API-RTCIceCandidate-relatedPort--3eb3f45b35.md)) are not used at all by [ICE](../glossary/Glossary-ICE--30f30bdbea.md) itself; they are provided for analysis and diagnostic purposes only, and their inclusion may be blocked by security systems, so do not rely on them having non-`null` values.

## Value

A string which contains the candidate's related address.
For both peer and server reflexive candidates, the related address (and related port) are the base for that server or peer reflexive candidate.
For relay candidates, the related address and port are set to the mapped address selected by the TURN server.

For host candidates, `relatedAddress` is `null`, meaning the field is not included in the candidate's a-line.

## Usage notes

The related address is included in ICE candidates despite not being used by ICE itself.
`relatedAddress` can be used for diagnostic purposes; by observing the relationships between the various types of candidates and their addresses and related addresses.
`relatedAddress` can also be used by Quality-of-Service (QoS) mechanisms.

Here's an [SDP](Web-API-WebRTC_API-Protocols--39587c685a.md) attribute line (a-line) describing an ICE candidate discovered by the STUN server:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 6502 typ srflx raddr 198.51.100.45 rport 32768 generation 0
```

The remote address, `relatedAddress`, is the dotted quad (for IPv4) or colon-delineated 64-bit address (for IPv6) immediately following the text `"raddr"`, or `"198.51.100.45"`.

## Examples

In this example, the candidate's [type](Web-API-RTCIceCandidate-type--3578e4955b.md) is checked, and then debugging output is presented, based on the candidate type, including the candidate's [ip](Web-API-RTCIceCandidate-address--4782440c74.md) and `relatedAddress`.

```js
switch (candidate.type) {
  case "host":
    console.log(`Host candidate's IP address is ${candidate.address}`);
    break;
  case "srflx":
    console.log(
      `Server reflexive candidate's base address is ${candidate.relatedAddress}; reachable at ${candidate.address}`,
    );
    break;
  case "prflx":
    console.log(
      `Peer reflexive candidate's base address is ${candidate.relatedAddress}; reachable at ${candidate.address}`,
    );
    break;
  case "relay":
    console.log(
      `Relay candidate's address assigned by the TURN server is ${candidate.relatedAddress}; reachable at ${candidate.address}`,
    );
    break;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedAddress)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedAddress)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [RTCIceCandidate.relatedPort](Web-API-RTCIceCandidate-relatedPort--3eb3f45b35.md)
- [RTCIceCandidate.address](Web-API-RTCIceCandidate-address--4782440c74.md) and [RTCIceCandidate.port](Web-API-RTCIceCandidate-port--ca6f1aa245.md)
