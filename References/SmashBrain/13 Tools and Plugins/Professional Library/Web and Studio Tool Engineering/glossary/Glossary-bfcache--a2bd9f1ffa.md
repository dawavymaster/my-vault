---
title: MDN — bfcache
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/bfcache
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f7c33e01fd24fdca91153b13f1ecb0d04ef065288a189aaceb4a77c31b9c84a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 238
---

# MDN — bfcache

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Monitoring bfcache blocking reasons](../web-api/Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md) · [Window: unload event](../web-api/Web-API-Window-unload_event--c3a1465529.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/bfcache) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/bfcache/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/bfcache/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The **back/forward** cache, or **bfcache**, is a performance-enhancing feature available in modern browsers that enables instant back and forward navigation between previously-visited pages. It does this by storing a complete snapshot of a page as the user navigates away from it; the browser can then quickly restore the snapshot if the user decides to return to it, rather than needing to repeat the network requests required to load the page.

The snapshot contains the entire page in memory, including the JavaScript heap; in-progress code is paused when the user navigates away and resumed when they return to the page. A regular HTTP cache entry on the other hand contains only responses to previous requests. The bfcache therefore provides faster results than the HTTP cache.

The downside is that bfcache entries require more resources, and create complexity in terms of how to represent in-progress code. Some code features (for example the [`unload`](../web-api/Web-API-Window-unload_event--c3a1465529.md) handler) are not compatible, so their presence on a page blocks it from using the bfcache.

The bfcache is great for performance, so it is in your interests to make sure your pages are not blocked from using it. You can use the [`notRestoredReasons` API](../web-api/Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md) to monitor whether pages are blocked from using the bfcache, and reasons why.

## See also

- [Back and forward cache](https://web.dev/articles/bfcache) on web.dev (2023)
