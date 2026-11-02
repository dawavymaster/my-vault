---
title: MDN — Browsing context
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Browsing_context
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 96feae57732ae30ccf2971bfff78b43906efe405560da898be231556d037f53e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — Browsing context

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Origin](Glossary-Origin--63ebd9f4a6.md) · [BroadcastChannel](../web-api/Web-API-BroadcastChannel--d8b5b393dd.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Window: crossOriginIsolated property](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) · [Cross-Origin-Opener-Policy (COOP) header](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) · [Progressive web apps](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Browsing_context) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/browsing_context/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/browsing_context/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **browsing context** is an environment in which a browser displays a [Document](../web-api/Web-API-Document--50ea3a2869.md).
In modern browsers, it usually is a _tab_, but it can be a _window_, a _popup_, a [web application](../web-progressive_web_apps/Web-Progressive_web_apps--84dda2bff7.md), or even a part of a page such as a _frame_ or an _iframe_.

Each browsing context has an origin (that of the active document) and an ordered history of previously displayed documents.
Communication and resource sharing between browsing contexts is constrained, in particular between cross-origin contexts.
For example, a [BroadcastChannel](../web-api/Web-API-BroadcastChannel--d8b5b393dd.md) can only be opened and used to communicate between same-origin contexts.

A browsing context may be part of a **browsing context group**, which is a set of **browsing contexts** that share common contexts, such as history, cookies, storage mechanisms and so on.
The browsing contexts within a group retain references to each other, and therefore, can inspect each other's global objects and post messages to each other.

By default, a document opened in a browser context group is opened in the same group, whether or not it is cross-origin or same-origin.
The [Cross-Origin-Opener-Policy](../web-http/Web-HTTP-Reference-Headers-Cross-Origin-Opener-Policy--ddf747e57a.md) can be used to control whether the document is instead opened in its own new browsing context group and [cross-origin isolated](../web-api/Web-API-Window-crossOriginIsolated--d1def33378.md) from other contexts (in particular cross-origin contexts).
This can mitigate the risk of cross-origin attacks and the side-channel attacks referred to as [XS-Leaks](https://xsleaks.dev/).

## See also

- Related glossary terms:
  - [Origin](Glossary-Origin--63ebd9f4a6.md)
