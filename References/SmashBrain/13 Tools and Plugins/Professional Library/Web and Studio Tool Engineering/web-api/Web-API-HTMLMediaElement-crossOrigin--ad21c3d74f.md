---
title: 'MDN — HTMLMediaElement: crossOrigin property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/crossOrigin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66b13b00ba0e7e0a7c34c145b16f0f227c0cca3a9bffeb0d903691d90712fda1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 164
---

# MDN — HTMLMediaElement: crossOrigin property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLLinkElement: crossOrigin property](Web-API-HTMLLinkElement-crossOrigin--324111324c.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLScriptElement: crossOrigin property](Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md) · [Request: credentials property](Web-API-Request-credentials--6a56f4f003.md) · [Request: mode property](Web-API-Request-mode--ccf8750b05.md) · [`crossorigin` HTML attribute](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/crossOrigin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/crossorigin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/crossorigin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.crossOrigin`

## Reference text

The **`HTMLMediaElement.crossOrigin`** property is the CORS setting for this media element. See [CORS settings attributes](../web-html/Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for details.

## Value

A string of a keyword specifying the CORS mode to use when fetching the resource. Possible values are:

- `anonymous` or the empty string (`""`)
  - : Requests sent by the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) will use the `cors` [mode](Web-API-Request-mode--ccf8750b05.md) and the `same-origin` [credentials](Web-API-Request-credentials--6a56f4f003.md) mode. This means that CORS is enabled and credentials are sent _if_ the resource is fetched from the same origin from which the document was loaded.
- `use-credentials`
  - : Requests sent by the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) will use the `cors` [mode](Web-API-Request-mode--ccf8750b05.md) and the `include` [credentials](Web-API-Request-credentials--6a56f4f003.md) mode. All resources requests by the element will use CORS, regardless of what domain the fetch is from.

If the `crossOrigin` property is specified with any other value, it is the same as specifying as the `anonymous`.

If the `crossOrigin` property is not specified, the resource is fetched without CORS (the `no-cors` [mode](Web-API-Request-mode--ccf8750b05.md) and the `same-origin` [credentials](Web-API-Request-credentials--6a56f4f003.md) mode).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/crossOrigin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/crossOrigin)

## See also

- [HTMLImageElement.crossOrigin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/crossOrigin)
- [HTMLLinkElement.crossOrigin](Web-API-HTMLLinkElement-crossOrigin--324111324c.md)
- [HTMLScriptElement.crossOrigin](Web-API-HTMLScriptElement-crossOrigin--0e449a8ec8.md)
