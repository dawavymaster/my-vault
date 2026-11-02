---
title: MDN — TCP handshake
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/TCP_handshake
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3917fc128c34ba3705cd8daf8dcac27f34fa783b9e890f1f1f64dea9980735e8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 314
---

# MDN — TCP handshake

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Transport Layer Security (TLS)](Glossary-TLS--e0a20952b0.md) · [Transport Layer Security (TLS)](../web-security/Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/TCP_handshake) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/tcp_handshake/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/tcp_handshake/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

[TCP (Transmission Control Protocol)](https://developer.mozilla.org/en-US/docs/Glossary/TCP) uses a **three-way handshake** (aka TCP-handshake, three message handshake, and/or SYN-SYN-ACK) to set up a TCP/IP connection over an IP based network. Similarly, a **four-way handshake** is used to terminate the connection.

The three messages transmitted by TCP to negotiate and start a TCP session are nicknamed SYN, _SYN-ACK_, and ACK for **SYN**chronize, **SYN**chronize-**ACK**nowledgement, and **ACK**nowledge respectively. The three message mechanism is designed so that two computers that want to pass information back and forth to each other can negotiate the parameters of the connection before transmitting data such as HTTP browser requests.

1. The initiator, generally the browser, sends a TCP SYNchronize packet to the other host, generally the server.
2. The server receives the SYN and sends back a SYNchronize-ACKnowledgement.
3. The initiator receives the server's SYN-ACK and sends an ACKnowledge. The server receives ACK and the TCP socket connection is established.

This handshake step happens after a [DNS lookup](https://developer.mozilla.org/en-US/docs/Glossary/DNS) and before the [TLS](Glossary-TLS--e0a20952b0.md) handshake, when creating a secure connection. The connection can be terminated independently by each side of the connection via a four-way handshake, where a pair of FIN (finish) and ACK messages are sent and received independently by each side.

1. The initiator sends a FIN packet to the other host.
2. The other host sends an ACK packet back to the initiator.
3. Now, the connection is half-closed, and the other host can still send data. (For example, the server can finish off sending data to the client when the client has closed its connection to the server.)
4. The other host sends a FIN packet to the initiator.
5. The initiator sends an ACK packet back to the other host.

## See also

- [Transport Layer Security (TLS) protocol](../web-security/Web-Security-Defenses-Transport_Layer_Security--8546cf37eb.md)
- Related glossary terms:
  - [HTTPS](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)
- [Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) on Wikipedia
