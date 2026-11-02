---
title: 'MDN — HTMLLinkElement: crossOrigin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/crossOrigin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d12d21f49dc5798f50ffb4e46718ce2e1e8dbbd23da8a6ed397d874cacaefc1c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — HTMLLinkElement: crossOrigin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) · [HTMLMediaElement: crossOrigin property](Web-API-HTMLMediaElement-crossOrigin--ad21c3d74f.md) · [HTMLScriptElement: crossOrigin property](Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md) · [Request: credentials property](Web-API-Request-credentials--6a56f4f003.md) · [Request: mode property](Web-API-Request-mode--ccf8750b05.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/crossOrigin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/crossorigin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmllinkelement/crossorigin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLLinkElement.crossOrigin`

## Reference text

The **`crossOrigin`** property of the [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) interface specifies the Cross-Origin Resource Sharing ([CORS](../glossary/Glossary-CORS--da176def7b.md)) setting to use when retrieving the resource.

## Value

A string of a keyword specifying the CORS mode to use when fetching the resource. Possible values are:

- `anonymous` or the empty string (`""`)
  - : Requests sent by the [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) will use the `cors` [mode](Web-API-Request-mode--ccf8750b05.md) and the `same-origin` [credentials](Web-API-Request-credentials--6a56f4f003.md) mode. This means that CORS is enabled and credentials are sent _if_ the resource is fetched from the same origin from which the document was loaded.
- `use-credentials`
  - : Requests sent by the [HTMLLinkElement](Web-API-HTMLLinkElement--1bb580b98a.md) will use the `cors` [mode](Web-API-Request-mode--ccf8750b05.md) and the `include` [credentials](Web-API-Request-credentials--6a56f4f003.md) mode. All resources requests by the element will use CORS, regardless of what domain the fetch is from.

If the `crossOrigin` property is specified with any other value, it is the same as specifying as the `anonymous`.

If the `crossOrigin` property is not specified, the resource is fetched without CORS (the `no-cors` [mode](Web-API-Request-mode--ccf8750b05.md) and the `same-origin` [credentials](Web-API-Request-credentials--6a56f4f003.md) mode).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/crossOrigin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLLinkElement/crossOrigin)

## See also

- [HTMLImageElement.crossOrigin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/crossOrigin)
- [HTMLMediaElement.crossOrigin](Web-API-HTMLMediaElement-crossOrigin--ad21c3d74f.md)
- [HTMLScriptElement.crossOrigin](Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md)
