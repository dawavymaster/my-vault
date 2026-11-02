---
title: 'MDN — MathMLAnchorElement: search property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/search
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5d8cc8bdab437280cab0682ba672513a4c561b0c98eb9c5fcc8429f2b7c7c8ac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 153
upstream_status:
- experimental
---

# MDN — MathMLAnchorElement: search property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) · [URL: search property](Web-API-URL-search--df33e1060c.md) · [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) · [<a>](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/search) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/search/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/search/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.MathMLAnchorElement.search`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/search)

The **`search`** property of the [MathMLAnchorElement](Web-API-MathMLAnchorElement--a5546238a4.md) interface is a search string, also called a _query string_, that is a string containing a `"?"` followed by the parameters of the [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element's `href`. If the URL does not have a search query, this property contains an empty string, `""`.

This property can be set to change the query string of the URL. When setting, a single `"?"` prefix is added to the provided value, if not already present. Setting it to `""` removes the query string.

The query is [percent-encoded](../glossary/Glossary-Percent-encoding--d7022a533d.md) when setting but not percent-decoded when reading.

The [URL.searchParams](https://developer.mozilla.org/en-US/docs/Web/API/URL/searchParams) property is a [URLSearchParams](Web-API-URLSearchParams--796a7aa970.md) object that enables parsing the parameters from the query string. See also [URL.search](Web-API-URL-search--df33e1060c.md).

## Value

A string.

## Examples

### Basic usage

Given this MathML:

```html
<math>
  <a id="myAnchor" href="https://example.com/subsection?q=123"> ... </a>
</math>
```

you can get the `search` string of the anchor like this:

```js
const mathAnchor = document.getElementById("myAnchor");
mathAnchor.search; // returns '?q=123'
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/search)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/search)

## See also

- The MathML [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element
