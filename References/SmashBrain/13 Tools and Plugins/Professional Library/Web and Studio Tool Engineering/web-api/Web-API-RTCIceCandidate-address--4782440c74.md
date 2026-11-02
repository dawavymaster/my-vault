---
title: 'MDN — RTCIceCandidate: address property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/address
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3d4ce7360bcca8bfd531297b80471449c22c1875814a82a39dbe4111fabe058b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 382
---

# MDN — RTCIceCandidate: address property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) · [RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md) · [RTCIceCandidate: RTCIceCandidate() constructor](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: addIceCandidate() method](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md) · [RTCPeerConnection: setConfiguration() method](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/address) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/address/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcicecandidate/address/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCIceCandidate.address`

## Reference text

The **[RTCIceCandidate](Web-API-RTCIceCandidate--4fed0f4188.md)** interface's read-only **`address`** property is a string providing the IP address of the device which is the source of the candidate.
The `address` is `null` by default if not otherwise specified.

The `address` field's value is set from the `candidateInfo` options object passed to the [RTCIceCandidate()](Web-API-RTCIceCandidate-RTCIceCandidate--d018a9b15f.md) constructor.
You can't specify the value of `address` directly in the options object, but its value is automatically extracted from the object's `candidate` a-line, if it's formatted properly.

## Value

A string providing the IP address from which the candidate comes.

> [!NOTE]
> If `port` is `null` — and
> `port` is supported by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) — passing the
> candidate to [addIceCandidate()](Web-API-RTCPeerConnection-addIceCandidate--90d3cd46a4.md)
> will fail, throwing an `OperationError` exception.

## Security notes

It's important to note here that although WebRTC does not require the two peers on an
[RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) to know one another's true IP addresses, the
`address` property on `RTCIceCandidate` _can_ expose more
information about the source of the remote peer than the user expects. The IP address
can be used to derive information about the remote device's location, network topology,
and so forth. It can also be used for [fingerprinting](../glossary/Glossary-Fingerprinting--9231530397.md) purposes.

The candidate IP addresses are _always_ exposed to the application through
`address`, and unsavory applications can in turn potentially reveal the
address to the user. This can occur without the remote peer's consent.

Applications being built with user privacy and security in mind can choose to limit the
permitted candidates to relay candidates only. Doing so prevents the remote user's
address from being exposed, but reduces the pool of available candidates to choose from.
To do this, configure the ICE agent's ICE transport policy with an object confirming to the `configuration` property described in [RTCPeerConnection.setConfiguration](Web-API-RTCPeerConnection-setConfiguration--5530235d34.md), like this:

```js
const rtcConfig = {
  iceServers: [
    {
      urls: "turn:my-turn.server.ip",
      username: "username",
      credential: "password",
    },
  ],
  iceTransportPolicy: "relay",
};
```

By setting `iceTransportPolicy` to `"relay"`,
any host candidates (candidates where the IP address is the peer's own IP address) are
left out of the pool of candidates, as are any other candidates which aren't relay candidates.

## Usage notes

Consider this [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) attribute line (a-line) which describes an ICE candidate:

```plain
a=candidate:4234997325 1 udp 2043278322 192.0.2.172 44323 typ host
```

The fifth field, `"192.0.2.172"` is the IP address in this candidate's a-line string.

## Examples

This code snippet uses the value of `address` to implement an IP address based ban feature.

```js
if (ipBanList.includes(candidate.address)) {
  rejectCandidate(candidate);
} else {
  acceptCandidate(candidate);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/address)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCIceCandidate/address)
