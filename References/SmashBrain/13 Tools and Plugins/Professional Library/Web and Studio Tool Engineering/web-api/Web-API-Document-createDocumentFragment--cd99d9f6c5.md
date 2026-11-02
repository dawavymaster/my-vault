---
title: 'MDN — Document: createDocumentFragment() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/createDocumentFragment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fcde5cdf24f7dd3b282be174a0c9f55afd34098f561455d6bca58ddee8220dcd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 163
---

# MDN — Document: createDocumentFragment() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMImplementation: createDocument() method](Web-API-DOMImplementation-createDocument--711e88138d.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Node](Web-API-Node--b814dc1657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/createDocumentFragment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createdocumentfragment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createdocumentfragment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.createDocumentFragment`

## Reference text

Creates a new empty [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) into which
DOM nodes can be added to build an offscreen DOM tree.

## Syntax

```js-nolint
createDocumentFragment()
```

### Parameters

None.

### Return value

A newly created, empty, [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) object, which is ready to have
nodes inserted into it.

## Usage notes

`DocumentFragment`s are DOM [Node](Web-API-Node--b814dc1657.md) objects which are never part
of the main DOM tree. The usual use case is to create the document fragment, append
elements to the document fragment and then append the document fragment to the DOM tree.
In the DOM tree, the document fragment is replaced by all its children.

Since the document fragment is _in memory_ and not part of the main DOM tree,
using document fragments could result in [better performance](https://johnresig.com/blog/dom-documentfragments/)
in some older engines.

You can also use the `DocumentFragment` constructor to create a new
fragment:

```js
const fragment = new DocumentFragment();
```

## Examples

This example creates a list of major web browsers in a `DocumentFragment`,
then adds the new DOM subtree to the document to be displayed.

### HTML

```html
<ul id="ul"></ul>
```

### JavaScript

```js
const element = document.getElementById("ul"); // assuming ul exists
const fragment = document.createDocumentFragment();
const browsers = ["Firefox", "Chrome", "Opera", "Safari"];

browsers.forEach((browser) => {
  const li = document.createElement("li");
  li.textContent = browser;
  fragment.appendChild(li);
});

element.appendChild(fragment);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createDocumentFragment)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createDocumentFragment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createDocumentFragment)

## See also

- [document.implementation.createDocument()](Web-API-DOMImplementation-createDocument--711e88138d.md)
- [documentFragment](Web-API-DocumentFragment--bb1a5af191.md)
