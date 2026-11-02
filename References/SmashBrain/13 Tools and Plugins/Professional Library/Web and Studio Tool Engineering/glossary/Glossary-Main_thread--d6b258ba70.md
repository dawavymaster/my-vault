---
title: MDN — Main thread
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Main_thread
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26b0575a41956e9f29a011d88713cae461958e0e5610e57520092427682268d6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — Main thread

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Thread](Glossary-Thread--adfd9978c2.md) · [Asynchronous JavaScript](../learn_web_development/Learn_web_development-Extensions-Async_JS--cb6956a1cd.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) · [Using Service Workers](../web-api/Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md) · [Web Workers API](../web-api/Web-API-Web_Workers_API--375311b38e.md) · [Using Web Workers](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Main_thread) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/main_thread/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/main_thread/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **main thread** is where a browser processes user events and paints. By default, the browser uses a single thread to run all the JavaScript in your page, as well as to perform layout, reflows, and garbage collection. This means that long-running JavaScript functions can block the thread, leading to an unresponsive page and a bad user experience.

Unless intentionally using a [web worker](../web-api/Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md), such as a [service worker](../web-api/Web-API-Service_Worker_API-Using_Service_Workers--82be93e4d0.md), JavaScript runs on the main thread, so it's easy for a script to cause delays in event processing or painting. The less work required of the main thread, the more that thread can respond to user events, paint, and generally be responsive to the user.

## See also

- [Asynchronous JavaScript](../learn_web_development/Learn_web_development-Extensions-Async_JS--cb6956a1cd.md)
- [Web worker API](../web-api/Web-API-Web_Workers_API--375311b38e.md)
- [Service worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md)
- Related glossary terms:
  - [Thread](Glossary-Thread--adfd9978c2.md)
