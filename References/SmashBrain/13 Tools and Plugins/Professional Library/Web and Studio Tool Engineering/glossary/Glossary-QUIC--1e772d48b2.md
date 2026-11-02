---
title: MDN — QUIC
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/QUIC
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea5dad7424b607ea33517b8d8cb5a63c29b7a1ce3901489c378992190ec36788
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — QUIC

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](Glossary-HTTP--6db631c8fe.md) · [UDP (User Datagram Protocol)](Glossary-UDP--b336a89648.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/QUIC) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/quic/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/quic/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**QUIC** is a multiplexed transport protocol implemented on [UDP](Glossary-UDP--b336a89648.md). It is used instead of [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) as the transport layer in [HTTP/3](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%203).

QUIC was designed to provide quicker setup and lower [latency](https://developer.mozilla.org/en-US/docs/Glossary/latency) for [HTTP](Glossary-HTTP--6db631c8fe.md) connections. In particular:

- In TCP, the initial TCP handshake is optionally followed by a TLS handshake, which must complete before data can be transmitted. Since TLS is almost ubiquitous now, QUIC integrates the TLS handshake into the initial QUIC handshake, reducing the number of messages that must be exchanged during setup.

- HTTP/2 is a multiplexed protocol, allowing multiple simultaneous HTTP transactions. However, the transactions are multiplexed over a single TCP connection, meaning that packet loss and subsequent retransmissions at the TCP layer can block all transactions. QUIC avoids this by running over UDP and implementing packet loss detection and retransmission separately for each stream, meaning that packet loss only blocks the particular stream whose packets were lost.

## See also

- Related glossary terms
  - [HTTP](Glossary-HTTP--6db631c8fe.md), [HTTP/2](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%202), [HTTP/3](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%203)
  - [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP), [UDP](Glossary-UDP--b336a89648.md)
  - [Latency](https://developer.mozilla.org/en-US/docs/Glossary/Latency), [Head-of-line blocking](https://developer.mozilla.org/en-US/docs/Glossary/head%20of%20line%20blocking)
- [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html)
- [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114.html)
