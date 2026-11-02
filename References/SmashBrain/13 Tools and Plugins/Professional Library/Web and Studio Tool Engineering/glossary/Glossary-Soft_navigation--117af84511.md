---
title: MDN — Soft navigation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Soft_navigation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 039d6e073407893cd4870bf14b7a7cf80c8f023ce7aaad48475c5c3798526bef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — Soft navigation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript frameworks and libraries](../learn_web_development/Learn_web_development-Core-Frameworks_libraries--528708d615.md) · [Fetch API](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) · [InteractionContentfulPaint](../web-api/Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [PerformanceSoftNavigation](../web-api/Web-API-PerformanceSoftNavigation--5894b4f55d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Soft_navigation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/soft_navigation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/soft_navigation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A soft navigation is a client-side routing navigation used by [Single Page Applications (SPAs)](https://developer.mozilla.org/en-US/docs/Glossary/SPA) to load new content.

Typically, clicking a link on a webpage loads a completely new page (a "hard navigation"), which can result in considerable unnecessary work, and loss of state when navigating between similar pages on a site.

Modern JavaScript frameworks use client-side routing to intercept link clicks, update the content on the current page (perhaps after making [Fetch](../web-api/Web-API-Fetch_API--d5bc7c93f8.md) calls), and then update the URL in the address bar while pushing a history state entry for the resulting navigation.

The net effect appears to be a navigation to the user (but hopefully faster than a hard navigation), which the browser will see as the same page.

The [PerformanceSoftNavigation](../web-api/Web-API-PerformanceSoftNavigation--5894b4f55d.md) and [InteractionContentfulPaint](../web-api/Web-API-InteractionContentfulPaint--3fbf1373f1.md) APIs allow measurement of soft navigations outside of a framework for performance metrics.

## See also

- [Single-page application](https://en.wikipedia.org/wiki/Single-page_application) (Wikipedia)
- [Understanding client-side JavaScript frameworks](../learn_web_development/Learn_web_development-Core-Frameworks_libraries--528708d615.md)
- Related glossary terms:
  - [SPA](https://developer.mozilla.org/en-US/docs/Glossary/SPA)
- Popular SPA frameworks:
  - [React](https://react.dev/)
  - [Angular](https://angular.dev/)
  - [Vue.JS](https://vuejs.org/)
