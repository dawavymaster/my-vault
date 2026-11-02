---
title: MDN — Head-of-line blocking
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Head_of_line_blocking
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 762c4a4832c789070e92bdf081897b3cf565a6603cda6087b20d0327206936f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 339
---

# MDN — Head-of-line blocking

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP](Glossary-HTTP--6db631c8fe.md) · [Packet](Glossary-Packet--e2410585e1.md) · [QUIC](Glossary-QUIC--1e772d48b2.md) · [UDP (User Datagram Protocol)](Glossary-UDP--b336a89648.md) · [Populating the page: how browsers work](../web-performance/Web-Performance-Guides-How_browsers_work--b1ce4900f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Head_of_line_blocking) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/head_of_line_blocking/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/head_of_line_blocking/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

In computer networking, **head-of-line blocking** (_HOL blocking_) refers to a performance bottleneck that occurs when a queue of [packets](Glossary-Packet--e2410585e1.md) is held up by the first packet in the queue, even though other packets in the queue could be processed.

In HTTP/1.1, requests on a single [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) connection are usually sent sequentially — a new request can't be made on the connection while waiting for a response to the previous request.
This can lead to HOL blocking problems even if there are several TCP connections between the client and server.

HTTP/1.1 defines an optional feature called _HTTP pipelining_ that unsuccessfully attempted to work around HOL blocking, by allowing requests to be sent without waiting for earlier responses.
Unfortunately the design of HTTP/1.1 means that responses must be returned in the same order as the requests were received, so HOL blocking can still occur if a request takes a long time to complete.
Network conditions such as congestion, packet loss (and the resulting TCP retransmissions), or [TCP slow start](https://developer.mozilla.org/en-US/docs/Glossary/TCP%20slow%20start) can also delay transmission and cause later responses to be blocked by earlier ones.

[HTTP/2](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%202) reduces application-level HOL blocking by introducing request and response _multiplexing_.
With this feature multiple requests and responses can be interleaved over a single TCP connection using independently numbered streams, and stream prioritization helps the server decide which streams to send first.
Packet loss at the transport layer can still cause HOL blocking across streams because HTTP/2 runs over TCP — a lost TCP segment can stall all streams carried on that connection until the lost data is retransmitted.

[HTTP/3](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%203) eliminates the transport-layer head-of-line blocking by using [QUIC](Glossary-QUIC--1e772d48b2.md) over [UDP](Glossary-UDP--b336a89648.md) and thus HOL problem on HTTP no longer exists.
QUIC provides multiple independent streams with per-stream loss recovery, so packet loss affects only the stream where it occurs rather than the entire connection. This removes the TCP-level HOL problem.

## See also

- Related glossary terms
  - [HTTP](Glossary-HTTP--6db631c8fe.md), [HTTP/2](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%202), [HTTP/3](https://developer.mozilla.org/en-US/docs/Glossary/HTTP%203)
  - [TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP), [QUIC](Glossary-QUIC--1e772d48b2.md), [UDP](Glossary-UDP--b336a89648.md)
- [Populating the page: how browsers work](../web-performance/Web-Performance-Guides-How_browsers_work--b1ce4900f0.md)
- [Head-of-line blocking](https://en.wikipedia.org/wiki/Head-of-line_blocking) on Wikipedia
