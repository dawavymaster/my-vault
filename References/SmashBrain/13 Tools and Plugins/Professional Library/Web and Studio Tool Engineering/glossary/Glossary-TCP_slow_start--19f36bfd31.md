---
title: MDN — TCP slow start
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/TCP_slow_start
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: afcd59362a52e188c24ac8c3f33e4ed84bdee56fc5bd22b85d2618590fceb90e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 192
---

# MDN — TCP slow start

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Overview of HTTP](../web-http/Web-HTTP-Guides-Overview--8a9d1372e8.md) · [Populating the page: how browsers work](../web-performance/Web-Performance-Guides-How_browsers_work--b1ce4900f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/TCP_slow_start) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/tcp_slow_start/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/tcp_slow_start/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

[TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) slow start is an algorithm that helps discover the available network bandwidth for packet transfer, and balance transmission speed according to the network's capabilities.
The mechanism rapidly increases the volume of information sent from a very low level to a threshold level. If congestion is detected the threshold is reset to a much reduced level and the slow start process starts again.
This prevents congestion when a network's capabilities are unknown or exceeded — at the beginning of a connection, after a period of inactivity, or after detecting congestion — without itself causing congestion.

Network congestion occurs when more data is sent than the network is able to transfer between nodes at any given time.
When a network is congested, machines on the network experience degraded quality of service, including slow data transfers and dropped packets.

The slow start algorithm is a major part of TCP congestion control, as it ensures that new connections progressively increase data rates and that those rates don't overwhelm other nodes.

## See also

- [Populating the page: how browsers work](../web-performance/Web-Performance-Guides-How_browsers_work--b1ce4900f0.md)
- [Overview of HTTP](../web-http/Web-HTTP-Guides-Overview--8a9d1372e8.md)
