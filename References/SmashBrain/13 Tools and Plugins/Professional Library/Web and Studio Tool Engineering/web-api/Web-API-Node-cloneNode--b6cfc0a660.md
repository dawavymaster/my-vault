---
title: 'MDN — Node: cloneNode() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/cloneNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dc44b05d279e9b2763d191b53f00badc75aaaf356a9e14dba720e1327a4ff49a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 409
---

# MDN — Node: cloneNode() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [Document: importNode() method](Web-API-Document-importNode--cf79120407.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLTemplateElement: content property](Web-API-HTMLTemplateElement-content--d461203e1c.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: appendChild() method](Web-API-Node-appendChild--4f942c0924.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/cloneNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/clonenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/clonenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Node.cloneNode`

## Reference text

The **`cloneNode()`** method of the [Node](Web-API-Node--b814dc1657.md) interface returns a duplicate of the node on which this method was called. Its parameter controls if the subtree contained in the node is also cloned or not.

By default, cloning a node copies all of its attributes and their values, including event listeners specified via attributes. By setting the `deep` parameter, you can also copy the subtree contained in the node. It does _not_ copy any other internal data, such as event listeners added using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or `onevent` properties (e.g., `node.onclick = someFunction`), or the painted image for a [canvas](../web-html/Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element.

The [Document.importNode()](Web-API-Document-importNode--cf79120407.md) method also creates a copy of a node. The difference is that `importNode()` clones the node in the context of the calling document, whereas `cloneNode()` uses the document of the node being cloned. The document context determines the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) for constructing any custom elements. For this reason, to clone nodes to be used in another document, use `importNode()` on the target document. The [HTMLTemplateElement.content](Web-API-HTMLTemplateElement-content--d461203e1c.md) is owned by a separate document, so it should also be cloned using `document.importNode()` so that custom element descendants are constructed using the definitions in the current document.

> [!WARNING]
> `cloneNode()` may lead to duplicate element IDs in a document! If the original node has an `id` attribute, and the clone will be placed in the same document, then you should modify the clone's ID to be unique.
>
> Also, `name` attributes may need to be modified, depending on whether duplicate names are expected.

## Syntax

```js-nolint
cloneNode()
cloneNode(deep)
```

### Parameters

- `deep` *[optional]*
  - : If `true`, then the node and its whole subtree,
    including text that may be in child [Text](Web-API-Text--2792566aeb.md) nodes,
    is also copied.

    If `false` or omitted, only the node will be cloned.
    The subtree, including any text that the node contains, is not cloned.

    Note that `deep` has no effect on [void elements](https://developer.mozilla.org/en-US/docs/Glossary/void%20element),
    such as the [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) and [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements.

    It defaults to `false`.

### Return value

The new [Node](Web-API-Node--b814dc1657.md) cloned.
The cloned node has no parent and is not part of the document,
_until_ it is added to another node that is part of the document,
using [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md) or a similar method.

## Example

### Using cloneNode()

```js
const p = document.getElementById("para1");
const p2 = p.cloneNode(true);
```

### Using cloneNode() with templates

Avoid using `cloneNode()` on the content of a [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) element, because if the template contains custom elements, they will not be upgraded until they are inserted into the document.

```js
class MyElement extends HTMLElement {
  constructor() {
    super();
    console.log("MyElement created");
  }
}
customElements.define("my-element", MyElement);

const template = document.createElement("template");
template.innerHTML = `<my-element></my-element>`;

const clone = template.content.cloneNode(true);
// No log here; my-element is undefined in the template's document
customElements.upgrade(clone);
// Still no log; my-element is still undefined in the template's document
document.body.appendChild(clone);
// Logs "MyElement created"; my-element is now upgraded
```

Instead, use `document.importNode()` to clone the template content, so that any custom elements are upgraded using the definitions in the current document:

```js
const clone = document.importNode(template.content, true);
// Logs "MyElement created"; my-element is upgraded using document's definitions
document.body.appendChild(clone);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/cloneNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/cloneNode)
