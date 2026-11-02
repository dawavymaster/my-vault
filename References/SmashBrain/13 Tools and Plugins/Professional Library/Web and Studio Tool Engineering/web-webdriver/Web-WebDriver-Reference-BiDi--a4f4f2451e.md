---
title: MDN — WebDriver BiDi reference
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 21e71805005e93a912a8d9137e4853968156bd7d243fe5f837be4b3deae1db00
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
---

# MDN — WebDriver BiDi reference

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebDriver BiDi modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/BiDi) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/webdriver/reference/bidi/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebDriver BiDi is a bidirectional protocol for browser automation that provides event-driven communication between the local end (the automation client) and the remote end (the browser).
This reference documents the modules, commands, and events available in WebDriver BiDi.

Unlike the HTTP request-response model of [WebDriver classic](https://developer.mozilla.org/en-US/docs/Web/WebDriver/Reference/Classic), BiDi enables real-time events and supports advanced automation scenarios through WebSocket-based communication.

- [Modules](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)
  - : Collections of related commands and events used in specific browser automation cases.
- [Commands](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)
  - : Asynchronous operations to inspect and control the behavior of browsers, manage browser sessions and contexts, execute scripts, monitor network activity, interact with DOM elements, and emulate browser APIs.
- [Events](Web-WebDriver-Reference-BiDi-Modules--fd461d2f92.md)
  - : Notifications sent by the remote end (the browser) signaling that something of interest has occurred.
