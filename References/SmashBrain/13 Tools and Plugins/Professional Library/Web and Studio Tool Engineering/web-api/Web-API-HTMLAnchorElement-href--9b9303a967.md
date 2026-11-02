---
title: 'MDN — HTMLAnchorElement: href property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/href
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a8c03615a9c5d52ff04a2e409b124571d885d4ebeee26f8bc970422b291a35ae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 246
---

# MDN — HTMLAnchorElement: href property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/href) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlanchorelement/href/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlanchorelement/href/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLAnchorElement.href`

## Reference text

The **`href`** property of the [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) interface is a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier) that returns the absolute URL corresponding to the element's `href` attribute (or an empty string if `href` is unset). Setting this property updates the element's `href` attribute to the provided value.

## Value

A string.

- If the `href` attribute is absent, the value is an empty string (`""`).
- If the `href` attribute is present but is not a valid relative or absolute URL, the value is the attribute's value as-is.
- If the `href` attribute is present and is a valid relative or absolute URL, the value is the absolute URL, resolved relative to the document's base URL. The empty string (`""`) is considered a valid relative URL, resolving to the document's base URL.

## Examples

A freshly created `<a>` element has no `href` attribute, so its `href` property returns an empty string.

```js
const anchor = document.createElement("a");
console.log(anchor.href); // ""
```

If the attribute is set to an empty string, the property returns the document's base URL because the empty string is a valid relative URL.

```js
anchor.href = "";
console.log(anchor.href); // "https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/href"
```

If the attribute is set to a relative URL, the property returns the absolute URL resolved against the document's base URL.

```js
anchor.href = "../../..";
console.log(anchor.href); // "https://developer.mozilla.org/en-US/docs/"
```

Note that the attribute's value remains as set, without resolution.

```js
console.log(anchor.getAttribute("href")); // "../../.."
```

If the attribute is set to an absolute URL, the property returns that absolute URL as-is.

```js
anchor.href = "https://example.com/path";
console.log(anchor.href); // "https://example.com/path"
```

If the attribute is set to an invalid URL, the property returns the attribute's value as-is.

```js
anchor.href = "https://";
console.log(anchor.href); // "https://"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/href)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAnchorElement/href)

## See also

- The [HTMLAnchorElement](Web-API-HTMLAnchorElement--788be217c9.md) interface it belongs to.
