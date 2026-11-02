---
title: 'MDN — RTCIceCandidate: port property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/port
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8f05ca9f91326f0f126ef2f98db3fdac5dce42d6611f8c16350e833ec4a37080
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 207
---

# MDN — RTCIceCandidate: port property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: address property](Web-API-RTCIceCandidate-address--4782440c74.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/port) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/port/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/port/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.port`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`port`** property contains the port
number on the device at the address given by [RTCIceCandidate.address](Web-API-RTCIceCandidate-address--4782440c74.md) at which the candidate's peer can be reached.

The `port` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `port` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line, if it's formatted properly.

## Value

A 16-bit number indicating the port number on the device at the address indicated by [address](Web-API-RTCIceCandidate-address--4782440c74.md) at which the candidate's peer can be reached.

`port` is initialized to `null` if it is not specified in the
`candidate`, or if the `candidate` string can't be parsed properly.

> [!NOTE]
> If `port` is `null`, passing the candidate to [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)
> will fail, throwing an `OperationError` exception.
> This applies only if the candidate implements `port`.

## Usage notes

Consider this [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) attribute line (a-line) which describes an ICE
candidate:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
```

The port number is found in the sixth field, which is `"44323"`. In this case, the value of `port` will be 44323.

## Examples

This code snippet fetches the IP address and port number of the candidate, storing them
into an object for future use.

```js
const candidateLoc = {
  address: candidate.ip,
  port: candidate.port,
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/port)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/port)
