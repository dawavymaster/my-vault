---
title: MDN — ICE
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/ICE
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 93efc224a36d60412cf1838f8df0c8c1ef12bdbea2e6dba31555f0dcd4283a6c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 184
---

# MDN — ICE

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCIceCandidate](../web-api/Web-API-RTCIceCandidate--4fed0f4188.md) · [WebRTC API](../web-api/Web-API-WebRTC_API--69874c4967.md) · [Introduction to WebRTC protocols](../web-api/Web-API-WebRTC_API-Protocols--39587c685a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/ICE) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ice/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ice/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**ICE** (_Interactive Connectivity Establishment_) is a framework used by [WebRTC](https://developer.mozilla.org/en-US/docs/Glossary/WebRTC) (among other technologies) for connecting two peers, regardless of network topology (usually for audio and video chat). This protocol lets two peers find and establish a connection with one another even though they may both be using Network Address Translator ([NAT](https://developer.mozilla.org/en-US/docs/Glossary/NAT)) to share a global IP address with other devices on their respective local networks.

The framework algorithm looks for the lowest-latency path for connecting the two peers, trying these options in order:

1. Direct UDP connection (In this case—and only this case—a [STUN](https://developer.mozilla.org/en-US/docs/Glossary/STUN) server is used to find the network-facing address of a peer)
2. Direct TCP connection, via the HTTP port
3. Direct TCP connection, via the HTTPS port
4. Indirect connection via a relay/[TURN](https://developer.mozilla.org/en-US/docs/Glossary/TURN) server (if a direct connection fails, e.g., if one peer is behind a firewall that blocks NAT traversal)

## See also

- [WebRTC](../web-api/Web-API-WebRTC_API--69874c4967.md), the principal web-related protocol which uses ICE
- [WebRTC protocols](../web-api/Web-API-WebRTC_API-Protocols--39587c685a.md)
- [RFC 8445](https://www.rfc-editor.org/rfc/rfc8445.html), the IETF specification for ICE
- [RTCIceCandidate](../web-api/Web-API-RTCIceCandidate--4fed0f4188.md), the interface representing an ICE candidate
