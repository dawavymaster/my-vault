---
title: MDN — Ajax
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/AJAX
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 777b7193b2d6fcd1f0991fdd355b7770c09cf99dfe72ba61531d6d400b035b1e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 185
---

# MDN — Ajax

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Making network requests with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/AJAX) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ajax/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/ajax/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Asynchronous JavaScript and XML (**Ajax**, or **AJAX**) is a web development technique in which a web app fetches content from the server by making asynchronous HTTP requests, and uses the new content to update the relevant parts of the page without requiring a full page load. This can make the page more responsive, because only the parts that need to be updated are requested.

Ajax can be used to create [single-page apps](https://developer.mozilla.org/en-US/docs/Glossary/SPA), in which the entire web app consists of a single document, which uses Ajax to update its content as needed.

Initially Ajax was implemented using the [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md) interface, but the [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md) API is more suitable for modern web applications: it is more powerful, more flexible, and integrates better with fundamental web app technologies such as [service workers](../web-api/Web-API-Service_Worker_API--dd1581f80f.md). Modern web frameworks also provide abstractions for Ajax.

This technique is so common in modern web development that the specific term "Ajax" is rarely used.

## See also

- [Learn: Making network requests with JavaScript](../learn_web_development/Learn_web_development-Core-Scripting-Network_requests--e713d2f579.md)
- [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md)
- Related glossary terms:
  - [Single-page application](https://developer.mozilla.org/en-US/docs/Glossary/SPA)
- [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [AJAX](https://en.wikipedia.org/wiki/AJAX) on Wikipedia
