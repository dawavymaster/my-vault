---
title: 'MDN — DocumentFragment: querySelector() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelector
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b98257f788665cade47357f1b4d0e07132dc4110e97c972876d276ed0d937fc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 201
---

# MDN — DocumentFragment: querySelector() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Element](Web-API-Element--269bf6482f.md) · [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelector) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentfragment/queryselector/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentfragment/queryselector/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DocumentFragment.querySelector`

## Reference text

The **`DocumentFragment.querySelector()`** method returns the
first element, or `null` if no matches are found, within the
[DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) (using depth-first pre-order traversal of the
document's nodes) that matches the specified group of selectors.

If the selector matches an ID and this ID is erroneously used several times in the
document, it returns the first matching element.

If the selectors specified in parameter are invalid a [DOMException](Web-API-DOMException--e2b088cb9e.md) with
a `SYNTAX_ERR` value is raised.

## Syntax

```js-nolint
querySelector(selectors)
```

### Parameters

- `selectors`
  - : A string containing one or more CSS selectors separated by
    commas.

### Return value

An [Element](Web-API-Element--269bf6482f.md) object representing the first element in the document
that matches the specified set of [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md), or `null` is returned if there are no matches.

## Examples

### Basic example

In this basic example, the first element in the [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) with
the class `myclass` is returned:

```js
const el = documentfragment.querySelector(".myclass");
```

### CSS syntax and the method's argument

The string argument pass to `querySelector` must follow the CSS syntax. To
match ID or selectors that do not follow the CSS syntax (by using semicolon or space
inappropriately for example), it's mandatory to escape the wrong character with a
double back slash:

```html
<div id="foo\bar"></div>
<div id="foo:bar"></div>
```

```js
document.querySelector("#foo\bar"); // Does not match anything
document.querySelector("#foo\\\\bar"); // Match the first div
document.querySelector("#foo:bar"); // Does not match anything
document.querySelector("#foo\\:bar"); // Match the second div
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelector)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelector)

## See also

- The [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) interface it belongs to.
