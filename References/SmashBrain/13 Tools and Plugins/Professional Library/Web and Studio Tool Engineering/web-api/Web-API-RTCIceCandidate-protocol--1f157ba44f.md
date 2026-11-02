---
title: 'MDN — RTCIceCandidate: protocol property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/protocol
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c106daab2d4fab3b708fcb40d3f81699cc1910a38cac979446249cd580290b8f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — RTCIceCandidate: protocol property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UDP (User Datagram Protocol)](../glossary/Glossary-UDP--b336a89648.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCIceCandidate: tcpType property](Web-API-RTCIceCandidate-tcpType--2c8d4932d7.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/protocol) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/protocol/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/protocol/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.protocol`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`protocol`** property is a string
which indicates whether the candidate uses [UDP](../glossary/Glossary-UDP--b336a89648.md) or [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) as its transport protocol.

The `protocol` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `protocol` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line, if it's formatted properly.

`protocol` is `null` by default if not specified properly in the SDP, but this is an error condition and will result in a thrown exception when you call [RTCPeerConnection.addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md).

## Value

A string that indicates what network protocol the candidate uses:

- `tcp`
  - : The candidate, if selected, would use [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) as the transport protocol for its data. The [tcpType](Web-API-RTCIceCandidate-tcpType--2c8d4932d7.md) property provides additional information about the kind of TCP candidate represented by the object.
- `udp`
  - : The candidate will use the [UDP](../glossary/Glossary-UDP--b336a89648.md) transport protocol for its data. This is the preferred protocol for media interactions because of its better performance profile.

> [!NOTE]
> If `protocol` is `null` — and `protocol` is supported by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) — passing the
> candidate to [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) will fail, throwing an `OperationError` exception.

## Usage notes

Here's an example candidate a-line from an ICE transaction:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
```

The third field, `"udp"`, is the protocol type, indicating that the
candidate would use the UDP transport protocol.

## Examples

This code snippet examines the value of `protocol` to decide if it should
look at the value of [tcpType](Web-API-RTCIceCandidate-tcpType--2c8d4932d7.md) to see if it's a
**simultaneous-open** (**S-O**) candidate.

```js
if (candidate.protocol === "tcp") {
  if (candidate.tcpType === "so") {
    adjustForSimultaneousOpen(candidate);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/protocol)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/protocol)
