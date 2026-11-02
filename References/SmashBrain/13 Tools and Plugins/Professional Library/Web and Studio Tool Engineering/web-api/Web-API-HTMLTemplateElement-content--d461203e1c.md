---
title: 'MDN — HTMLTemplateElement: content property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fd7879590ef790cc5259564dcd49b2161e1a3e5d968b53cde2551fe21028ee6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
---

# MDN — HTMLTemplateElement: content property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: importNode() method](Web-API-Document-importNode--cf79120407.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) · [Node: cloneNode() method](Web-API-Node-cloneNode--b6cfc0a660.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmltemplateelement/content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLTemplateElement.content`

## Reference text

The **`content`** property of the [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md) interface returns the `<template>` element's template contents as a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md). This content's [ownerDocument](https://developer.mozilla.org/en-US/docs/Web/API/Node/ownerDocument) is a separate [Document](Web-API-Document--50ea3a2869.md) from the one that contains the `<template>` element itself — unless the containing document is itself constructed for the purpose of holding template content.

The [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md) and [Document.importNode()](Web-API-Document-importNode--cf79120407.md) methods both create a copy of a node. The difference is that `importNode()` clones the node in the context of the calling document, whereas `cloneNode()` uses the document of the node being cloned. The document context determines the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) for constructing any custom elements. For this reason, use `document.importNode()` to clone the `content` fragment so that custom element descendants are constructed using the definitions in the current document, rather than the separate document that owns the template content. See the [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md) page's examples for more details.

## Value

A [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md).

## Examples

### Using importNode() with template content

```js
const templateElement = document.querySelector("#foo");
const documentFragment = document.importNode(templateElement.content, true);
// Now you can insert the documentFragment into the DOM
```

### The ownerDocument of template content

For `<template>` elements created in the context of a normal HTML document, the `ownerDocument` of the `content` is a separate, freshly created document:

```js
const template = document.createElement("template");
console.log(template.content.ownerDocument === document); // false
console.log(template.content.ownerDocument.URL); // "about:blank"
```

If the `<template>` element is created in the context of a document that itself was created for the purpose of holding template content, then the `ownerDocument` of the `content` is the same as that of the containing document:

```js
const template1 = document.createElement("template");
const docForTemplate = template1.content.ownerDocument;
const template2 = docForTemplate.createElement("template");
console.log(template2.content.ownerDocument === docForTemplate); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/content)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLTemplateElement/content)

## See also

- [HTMLTemplateElement](Web-API-HTMLTemplateElement--b44ba541ea.md)
