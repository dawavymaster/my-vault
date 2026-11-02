---
title: MDN — NotRestoredReasons
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b4726dbdf257d438e66178a3ed38d7152f84dfd4c1c17676295ea304d15aa8e1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 351
upstream_status:
- experimental
---

# MDN — NotRestoredReasons

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [PerformanceNavigationTiming: notRestoredReasons property](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md) · [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notrestoredreasons/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/notrestoredreasons/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NotRestoredReasons`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons)

The **`NotRestoredReasons`** interface of the [Performance API](https://developer.mozilla.org/en-US/docs/Web/API/Performance%20API) provides report data containing reasons why the current document was blocked from using the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)) on navigation.

These objects are accessed via the [PerformanceNavigationTiming.notRestoredReasons](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md) property.

## Instance properties

- [children](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/children) *[read-only]* *[experimental]*
  - : An array of `NotRestoredReasons` objects, one for each child [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) embedded in the current document, which may contain reasons why the top-level frame was blocked relating to the child frames. Each object has the same structure as the parent object — this way, any number of levels of embedded `<iframe>`s can be represented inside the object recursively. If the frame has no children, the array will be empty; if the document is in a cross-origin `<iframe>`, `children` will return `null`.
- [id](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/id) *[read-only]* *[experimental]*
  - : A string representing the `id` attribute value of the `<iframe>` the document is contained in (for example `<iframe id="foo" src="...">`). If the document is not in an `<iframe>` or the `<iframe>` has no `id` set, `id` will return `null`.
- [name](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/name) *[read-only]* *[experimental]*
  - : A string representing the `name` attribute value of the `<iframe>` the document is contained in (for example `<iframe name="bar" src="...">`). If the document is not in an `<iframe>` or the `<iframe>` has no `name` set, `name` will return `null`.
- [reasons](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/reasons) *[read-only]* *[experimental]*
  - : An array of [NotRestoredReasonDetails](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasonDetails) objects, each representing a reason why the navigated page was blocked from using the bfcache. If the document is in a cross-origin `<iframe>`, `reasons` will return `null`, but the parent document may show a `reason` of `"masked"` if any `<iframe>`s blocked bfcache usage for the top-level frame.
- [src](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/src) *[read-only]* *[experimental]*
  - : A string representing the path to the source of the `<iframe>` the document is contained in (for example `<iframe src="exampleframe.html">`). If the document is not in an `<iframe>`, `src` will return `null`.
- [url](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/url) *[read-only]* *[experimental]*
  - : A string representing the URL of the navigated page or `<iframe>`. If the document is in a cross-origin `<iframe>`, `url` will return `null`.

## Instance methods

- [toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `NotRestoredReasons` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Examples

See [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NotRestoredReasons)

## See also

- [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md)
- [PerformanceNavigationTiming.notRestoredReasons](Web-API-PerformanceNavigationTiming-notRestoredReasons--5aab0fb961.md)
