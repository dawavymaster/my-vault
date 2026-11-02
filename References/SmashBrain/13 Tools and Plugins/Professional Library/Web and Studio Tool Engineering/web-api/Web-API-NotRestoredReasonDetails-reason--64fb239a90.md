---
title: 'MDN — NotRestoredReasonDetails: reason property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails/reason
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 392bab97939803bd746b1668572df24b6ffc4ba52b891d771c5b9dd50a991058
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 390
upstream_status:
- experimental
---

# MDN — NotRestoredReasonDetails: reason property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [PerformanceNavigationTiming: notRestoredReasons property](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md) · [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md) · [WebSocket API (WebSockets)](Web-API-WebSockets_API--04504fba31.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [Window: unload event](Web-API-Window-unload_event--c3a1465529.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails/reason) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notrestoredreasondetails/reason/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notrestoredreasondetails/reason/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.NotRestoredReasonDetails.reason`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails/reason)

The **`reason`** read-only property of the
[NotRestoredReasonDetails](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails) interface returns a string describing a reason that the page was blocked from using the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)).

## Value

A string.

There are many different reasons why blocking could occur, and browsers can choose to implement their own specific reasons for blocking, based on how they operate. Developers should avoid depending on specific wording for reasons and be prepared to handle new reasons being added and deleted.

The initial values listed in the specification are:

- `"fetch"`
  - : While unloading, a fetch initiated by the current document (e.g., via [fetch()](Web-API-Window-fetch--920006feb5.md)) was canceled while ongoing. As a result, the page was not in a stable state that could be stored in the bfcache.
- `"lock"`
  - : While unloading, held locks and lock requests were terminated, so the page was not in a stable state that could be stored in the bfcache.
- `"masked"`
  - : The exact reason is hidden for privacy purposes. This value can mean one of the following:
    - The current document has children contained in a cross-origin [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), and they prevented storage in the bfcache.
    - The current Document could not be stored in the bfcache for user agent-specific reasons.
- `"navigation-failure"`
  - : The original navigation that created the current document errored, and storing the resulting error document in the bfcache was prevented.
- `"parser-aborted"`
  - : The current document never finished its initial HTML parsing, and storing the unfinished document in the bfcache was prevented.
- `"websocket"` *[experimental]*
  - : While unloading, an open [WebSocket](Web-API-WebSockets_API--04504fba31.md) connect was shut down, so the page was not in a stable state that could be stored in the bfcache.

Additional blocking reasons may be used by some browsers, for example:

- `"unload-listener"` *[experimental]*
  - : The page registers an [`unload`](Web-API-Window-unload_event--c3a1465529.md) handler, which prevents bfcache usage. This serves as a useful warning, as `unload` is deprecated. See [usage notes](Web-API-Window-unload_event--c3a1465529.md) for more information.
- `"response-cache-control-no-store"`
  - : The page uses `no-store` as a [Cache-Control](../web-http/Web-HTTP-Reference-Headers-Cache-Control--66cb2caf32.md) header value.
- `"related-active-contents"`
  - : The page was opened from another page that still has a reference to this page, for example using "duplicate tab" functionality.

## Examples

See [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails/reason)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails/reason)

## See also

- [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md)
- [PerformanceNavigationTiming.notRestoredReasons](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md)
