---
title: 'MDN — Element: getElementsByTagName() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagName
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e9d2ac767a8c6c4a2e723e55557dfa744a5f62ca9ce2d161a00f87a8d5b8fbb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — Element: getElementsByTagName() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) · [Document: getElementsByTagName() method](Web-API-Document-getElementsByTagName--1bbc914679.md) · [Element: tagName property](Web-API-Element-tagName--6262c95438.md) · [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) · [<linearGradient>](../web-svg/Web-SVG-Reference-Element-linearGradient--b644dd0828.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagName) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getelementsbytagname/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getelementsbytagname/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getElementsByTagName`

## Reference text

The
**`Element.getElementsByTagName()`** method returns a live
[HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of elements with the given [tag name](Web-API-Element-tagName--6262c95438.md).

All descendants of the
specified element are searched, but not the element itself. The returned list is
_live_, which means it updates itself with the DOM tree automatically.
Therefore, there is no need to call `Element.getElementsByTagName()` with
the same element and arguments repeatedly if the DOM changes in between calls.

When called on an HTML element in an HTML document, `getElementsByTagName`
lower-cases the argument before searching for it. This is undesirable when trying to
match [camel-cased](../glossary/Glossary-Camel_case--68838eb0f0.md) SVG elements (such as
[`<linearGradient>`](../web-svg/Web-SVG-Reference-Element-linearGradient--b644dd0828.md))
in an HTML document. Instead, use [Element.getElementsByTagNameNS()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagNameNS),
which preserves the capitalization of the tag name.

`Element.getElementsByTagName` is similar to
[Document.getElementsByTagName()](Web-API-Document-getElementsByTagName--1bbc914679.md), except that it only searches for
elements that are descendants of the specified element.

## Syntax

```js-nolint
getElementsByTagName(tagName)
```

### Parameters

- `tagName`
  - : The qualified name to look for. The special string
    `"*"` represents all elements. For compatibility with XHTML, lower-case
    should be used.

### Return value

A _live_ [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of elements with a matching tag name, in the order they appear. If no elements are found, the `HTMLCollection` is empty.

## Examples

```js
// Check the status of each data cell in a table
const table = document.getElementById("forecast-table");
const cells = table.getElementsByTagName("td");

for (const cell of cells) {
  const status = cell.getAttribute("data-status");
  if (status === "open") {
    // Grab the data
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagName)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getElementsByTagName)
