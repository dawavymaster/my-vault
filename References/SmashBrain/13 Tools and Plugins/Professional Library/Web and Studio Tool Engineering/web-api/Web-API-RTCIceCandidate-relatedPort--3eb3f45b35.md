---
title: 'MDN — RTCIceCandidate: relatedPort property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedPort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: db83fff69fe3f0a77b65698ef7a06a1dfb8a319f172a8cb3f3f7c54b7b52cc2d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 365
---

# MDN — RTCIceCandidate: relatedPort property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ICE](../glossary/Glossary-ICE--30f30bdbea.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCIceCandidate: port property](Web-API-RTCIceCandidate-port--ca6f1aa245.md) · [RTCIceCandidate: relatedAddress property](Web-API-RTCIceCandidate-relatedAddress--6a89c9101e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedPort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/relatedport/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/relatedport/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.relatedPort`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`relatedPort`** property indicates the port number of reflexive or relay candidates.

If the candidate is a host candidate (that is, its [address](Web-API-RTCIceCandidate-address--4782440c74.md) is in fact the real IP address of the remote peer), `relatedPort` is `null`.

The `relatedPort` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `relatedPort` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line, if it's formatted properly (the `rel-port` field).

The related address ([relatedAddress](Web-API-RTCIceCandidate-relatedAddress--6a89c9101e.md)) and port are not used at all by [ICE](../glossary/Glossary-ICE--30f30bdbea.md) itself; they are provided for
analysis and diagnostic purposes only, and their inclusion may be blocked by security systems, so do not rely on them having non-`null` values.

## Value

An unsigned 16-bit value containing the candidate's related port number, if any. For
both peer and server reflexive candidates, the related address and port describe the
base for that candidate. For relay candidates, the related address and port provide the
mapped address selected by the TURN server.

For host candidates, `relatedPort` is `null`, meaning the field is not included in the candidate's a-line.

## Usage notes

The related address and port are not used by ICE itself, and are only present for
diagnostic and Quality-of-Service purposes. They may in fact be omitted for security
reasons, but if present can be a useful tool during debugging. See the [Example](#examples), which shows a bit of this.

Here's an [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) attribute line (a-line) describing an ICE candidate
discovered by the STUN server:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 6502 typ srflx raddr 198.51.100.45 rport 32768 generation 0
```

The remote port, `relatedPort`, is the number immediately following the `"rport"` label on the a-line, or 32768.

## Examples

In this example, the candidate's [type](Web-API-RTCIceCandidate-type--3578e4955b.md) is
checked, and then debugging output is presented, based on the candidate type, including
the candidate's type, address (`ip` and [port](Web-API-RTCIceCandidate-port--ca6f1aa245.md)),
and related address ([relatedAddress](Web-API-RTCIceCandidate-relatedAddress--6a89c9101e.md) and `relatedPort`).

```js
const ip = candidate.address;
const port = candidate.port;
const relIP = candidate.relatedAddress;
const relPort = candidate.relatedPort;

if (relIP && relPort) {
  console.log(
    `Candidate type '${type}' — contact address: ${ip} ${port}, related address: ${relIP} ${relPort}`,
  );
} else {
  console.log(`Host candidate address is ${ip} ${port}`);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedPort)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/relatedPort)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Introduction to WebRTC protocols](Web-API-WebRTC_API-Protocols--39587c685a.md)
- [WebRTC connectivity](Web-API-WebRTC_API-Connectivity--f0252c1622.md)
- [Lifetime of a WebRTC session](Web-API-WebRTC_API-Session_lifetime--0b95590c5a.md)
- [RTCIceCandidate.relatedAddress](Web-API-RTCIceCandidate-relatedAddress--6a89c9101e.md)
- [RTCIceCandidate.address](Web-API-RTCIceCandidate-address--4782440c74.md) and [RTCIceCandidate.port](Web-API-RTCIceCandidate-port--ca6f1aa245.md)
