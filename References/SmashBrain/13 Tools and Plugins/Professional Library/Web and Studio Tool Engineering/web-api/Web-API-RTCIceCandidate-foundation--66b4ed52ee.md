---
title: 'MDN — RTCIceCandidate: foundation property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/foundation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 59db01f142982f5f81400bfb774080322ed71580901479a59d8ff791ea9f4da5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — RTCIceCandidate: foundation property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/foundation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/foundation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/foundation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.foundation`

## Reference text

The **`foundation`** read-only property of the [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) interface is a string that allows correlation of candidates from a common network path on multiple [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) objects.

Candidates share the same `foundation` if they:

- have the same type: "host", "relayed", "server reflexive", or "peer reflexive".
- have "bases" that share the same IP address and transport, but not necessarily the same port.
  Note that the IP address is that of the network interface from which the ICE agent sent the candidate.
- They come from a [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) or TURN server that has the same IP address.

This is used to help optimize ICE performance while prioritizing and correlating candidates that appear on multiple [RTCIceTransport](Web-API-RTCIceTransport--ffc588e933.md) objects.

## Value

A string which uniquely identifies the candidate across all `RTCIceTransport`s on which it is available.

> [!NOTE]
> If `port` is `null` — and `port` is supported by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) — passing the candidate to [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) will fail, throwing an `OperationError` exception.

## Usage notes

Consider this [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) attribute line (a-line) which describes an ICE candidate:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
```

The field `"4234997325"` is the foundation.

## Examples

This code snippet uses the `foundation` of two candidates to determine if they're actually the same candidate.

```js
if (candidate1.foundation === candidate2.foundation) {
  /* the two candidates are the same, even if they're on
     different transports */
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/foundation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/foundation)
