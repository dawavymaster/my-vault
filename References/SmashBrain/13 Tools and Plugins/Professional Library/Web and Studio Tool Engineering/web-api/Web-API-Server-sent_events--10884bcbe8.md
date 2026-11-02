---
title: MDN — Server-sent events
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c0b969c6334c98326584bcf9ddc8f2f5dffed481602a841cb3903381be953ebd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 210
---

# MDN — Server-sent events

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Making network requests with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventSource](Web-API-EventSource--fdbc31ce4f.md) · [Using server-sent events](Web-API-Server-sent_events-Using_server-sent_events--3e841a1f37.md) · [WebSocket API (WebSockets)](Web-API-WebSockets_API--04504fba31.md) · [JavaScript](../web-javascript/Web-JavaScript--814772e047.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/server-sent_events/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/server-sent_events/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- spec-urls: `https://html.spec.whatwg.org/multipage/server-sent-events.html#server-sent-events`

## Reference text

[MDN DefaultAPISidebar — Server Sent Events](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)*[worker availability: see upstream page]*

Traditionally, a web page has to send a request to the server to receive new data; that is, the page requests data from the server. With server-sent events, it's possible for a server to send new data to a web page at any time, by pushing messages to the web page. These incoming messages can be treated as _[Events](Web-API-Event--dafe6b375e.md) + data_ inside the web page.

## Concepts and usage

To learn how to use server-sent events, see our article [Using server-sent events](Web-API-Server-sent_events-Using_server-sent_events--3e841a1f37.md).

## Interfaces

- [EventSource](Web-API-EventSource--fdbc31ce4f.md)
  - : Defines all the features that handle connecting to a server, receiving events/data, errors, closing a connection, etc.

## Examples

- [Simple SSE demo using PHP](https://github.com/mdn/dom-examples/tree/main/server-sent-events)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)

## See also

### Tools

- [Mercure: a real-time communication protocol (publish-subscribe) built on top of SSE](https://mercure.rocks/)
- [Transmit: a native opinionated Server-Sent-Event (SSE) module built for AdonisJS](https://docs.adonisjs.com/guides/digging-deeper/server-sent-events)
- [EventSource polyfill for Node.js](https://github.com/EventSource/eventsource)
- intercooler.js [declarative SSE support](https://intercoolerjs.org/docs.html#sse)

### Related Topics

- [Learn: Making network requests with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md)
- [JavaScript](../web-javascript/Web-JavaScript--814772e047.md)
- [WebSockets](Web-API-WebSockets_API--04504fba31.md)

### Other resources

- [Creating a wall/feed social application](https://hacks.mozilla.org/2011/06/a-wall-powered-by-eventsource-and-server-sent-events/) powered by server-sent events and [its code on GitHub](https://github.com/mozilla/webowonder-demos/tree/master/demos/friends%20timeline).
