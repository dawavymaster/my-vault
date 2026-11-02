---
title: MDN — PresentationConnection
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 11ce17327c3369c3d27422db471c752f9a9c2d40bb63c542f1599be6886b18a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
upstream_status:
- experimental
---

# MDN — PresentationConnection

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Presentation API](Web-API-Presentation_API--3946057cb4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/presentationconnection/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/presentationconnection/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PresentationConnection`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection)*[secure context required]*

The **`PresentationConnection`** interface of the [Presentation API](Web-API-Presentation_API--3946057cb4.md) provides methods and properties for managing a single presentation. Each [presentation connection](https://www.w3.org/TR/presentation-api/#dfn-presentation-connection) is represented by a `PresentationConnection` object. Both the [controlling user agent](https://www.w3.org/TR/presentation-api/#dfn-controlling-user-agent) and [receiving user agent](https://www.w3.org/TR/presentation-api/#dfn-receiving-user-agent) _MUST_ implement `PresentationConnection`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection)

## Instance properties

- [PresentationConnection.binaryType](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/binaryType) *[experimental]*
  - : Returns either blob or arrayBuffer. When a `PresentationConnection` object is created, its [`binaryType`](https://www.w3.org/TR/presentation-api/#idl-def-presentationconnection-binarytype) IDL attribute _MUST_ be set to the string [`"arraybuffer"`](https://www.w3.org/TR/presentation-api/#dom-binarytype-arraybuffer).
- [PresentationConnection.id](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/id) *[read-only]* *[experimental]*
  - : Provides the presentation connection identifier.
- [PresentationConnection.state](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/state) *[read-only]* *[experimental]*
  - : Returns the [presentation connection](https://www.w3.org/TR/presentation-api/#dfn-presentation-connection)'s current state.
- [PresentationConnection.url](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/url) *[read-only]* *[experimental]*
  - : Returns the URL used to create or reconnect to the presentation.

## Instance methods

- [PresentationConnection.close()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/close) *[experimental]*
  - : Closes the current connection and sends a [PresentationConnectionCloseEvent](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnectionCloseEvent) to [close](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/close) event.
- [PresentationConnection.send()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/send) *[experimental]*
  - : Sends either binary or text data between a controlling browsing context and a presenting browsing context.
- [PresentationConnection.terminate()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/terminate) *[experimental]*
  - : Terminates the current connection and fires [terminate](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/terminate_event) event.

## Events

- [close](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/close_event) *[experimental]*
  - : Fired when there is a call to [PresentationConnection.close()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/close).
- [connect](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/connect_event) *[experimental]*
  - : Fired when a presentation connection is established.
- [message](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/message_event) *[experimental]*
  - : Fired when there is a call to [PresentationConnection.send()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/send).
- [terminate](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/terminate_event) *[experimental]*
  - : Fired when there is a call to [PresentationConnection.terminate()](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection/terminate).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PresentationConnection)
