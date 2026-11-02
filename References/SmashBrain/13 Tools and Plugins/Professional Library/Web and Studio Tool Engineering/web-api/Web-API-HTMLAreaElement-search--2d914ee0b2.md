---
title: 'MDN — HTMLAreaElement: search property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/search
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ec32c03301b1bb2b7e72659c3e221586b3bc418c3370bbeefcb3cb3c5418150
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — HTMLAreaElement: search property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) · [URL: search property](Web-API-URL-search--df33e1060c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/search) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/search/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlareaelement/search/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLAreaElement.search`

## Reference text

The **`search`** property of the [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) interface is a search string, also called a _query string_, that is a string containing a `"?"` followed by the parameters of the `<area>` element's `href`. If the URL does not have a search query, this property contains an empty string, `""`.

This property can be set to change the query string of the URL. When setting, a single `"?"` prefix is added to the provided value, if not already present. Setting it to `""` removes the query string.

The query is [percent-encoded](../glossary/Glossary-Percent-encoding--d7022a533d.md) when setting but not percent-decoded when reading.

Modern browsers provide
[`URLSearchParams`](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/get#examples)
and
[`URL.searchParams`](https://developer.mozilla.org/en-US/docs/Web/API/URL/searchParams#examples)
to make it easy to parse out the parameters from the query string.

See [URL.search](Web-API-URL-search--df33e1060c.md) for more information.

## Value

A string.

## Examples

### Getting the search string from an area link

```js
// An <area id="myArea" href="/en-US/docs/HTMLAreaElement?q=123"> element is in the document
const area = document.getElementById("myArea");
area.search; // returns '?q=123'
```

### Advanced parsing using URLSearchParams

Alternatively, [`URLSearchParams`](https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams/get#examples) can be used:

```js
let params = new URLSearchParams(queryString);
let q = parseInt(params.get("q"), 10); // returns the number 123
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/search)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAreaElement/search)

## See also

- The [HTMLAreaElement](Web-API-HTMLAreaElement--85e0a80794.md) interface it belongs to.
