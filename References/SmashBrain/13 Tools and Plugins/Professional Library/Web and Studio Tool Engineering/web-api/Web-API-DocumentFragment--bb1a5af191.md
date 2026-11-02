---
title: MDN — DocumentFragment
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b3b1786eb6526915aa23a09213868fb3053e15b19f66e48ab697d0d3d124834
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 406
---

# MDN — DocumentFragment

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: createDocumentFragment() method](Web-API-Document-createDocumentFragment--cd99d9f6c5.md) · [Document: getElementById() method](Web-API-Document-getElementById--c9318a2dca.md) · [DocumentFragment: getElementById() method](Web-API-DocumentFragment-getElementById--9ea9e38e23.md) · [DocumentFragment: moveBefore() method](Web-API-DocumentFragment-moveBefore--87c2c91671.md) · [DocumentFragment: querySelector() method](Web-API-DocumentFragment-querySelector--00dad8d065.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentfragment/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documentfragment/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DocumentFragment`

## Reference text

The **`DocumentFragment`** interface represents a minimal document object that has no parent.

It is used as a lightweight version of [Document](Web-API-Document--50ea3a2869.md) that stores a segment of a document structure comprised of nodes just like a standard document. The key difference is due to the fact that the document fragment isn't part of the active document tree structure. Changes made to the fragment don't affect the document.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment)

## Constructor

- [DocumentFragment()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/DocumentFragment)
  - : Creates and returns a new `DocumentFragment` object.

## Instance properties

_This interface has no specific properties, but inherits those of its parent, [Node](Web-API-Node--b814dc1657.md)._

- [DocumentFragment.childElementCount](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/childElementCount) *[read-only]*
  - : Returns the amount of child [elements](Web-API-Element--269bf6482f.md) the `DocumentFragment` has.
- [DocumentFragment.children](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/children) *[read-only]*
  - : Returns a live [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) containing all objects of type [Element](Web-API-Element--269bf6482f.md) that are children of the `DocumentFragment` object.
- [DocumentFragment.firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/firstElementChild) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) that is the first child of the `DocumentFragment` object, or `null` if there is none.
- [DocumentFragment.lastElementChild](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/lastElementChild) *[read-only]*
  - : Returns the [Element](Web-API-Element--269bf6482f.md) that is the last child of the `DocumentFragment` object, or `null` if there is none.

## Instance methods

_This interface inherits the methods of its parent, [Node](Web-API-Node--b814dc1657.md)._

- [DocumentFragment.append()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/append)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings after the last child of the document fragment.
- [DocumentFragment.prepend()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/prepend)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings before the first child of the document fragment.
- [DocumentFragment.querySelector()](Web-API-DocumentFragment-querySelector--00dad8d065.md)
  - : Returns the first [Element](Web-API-Element--269bf6482f.md) node within the `DocumentFragment`, in document order, that matches the specified selectors.
- [DocumentFragment.querySelectorAll()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/querySelectorAll)
  - : Returns a [NodeList](Web-API-NodeList--2c2c092e66.md) of all the [Element](Web-API-Element--269bf6482f.md) nodes within the `DocumentFragment` that match the specified selectors.
- [DocumentFragment.moveBefore()](Web-API-DocumentFragment-moveBefore--87c2c91671.md)
  - : Moves a given [Node](Web-API-Node--b814dc1657.md) inside the invoking `DocumentFragment` as a direct child, before a given reference node, without removing and then inserting the node.
- [DocumentFragment.replaceChildren()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment/replaceChildren)
  - : Replaces the existing children of a `DocumentFragment` with a specified new set of children.
- [DocumentFragment.getElementById()](Web-API-DocumentFragment-getElementById--9ea9e38e23.md)
  - : Returns the first [Element](Web-API-Element--269bf6482f.md) node within the `DocumentFragment`, in document order, that matches the specified ID. Functionally equivalent to [Document.getElementById()](Web-API-Document-getElementById--c9318a2dca.md).

## Usage notes

A common use for `DocumentFragment` is to create one, assemble a DOM subtree within it, then append or insert the fragment into the DOM using [Node](Web-API-Node--b814dc1657.md) interface methods such as [appendChild()](Web-API-Node-appendChild--4f942c0924.md), [append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append), or [insertBefore()](Web-API-Node-insertBefore--2ad499840a.md). Doing this moves the fragment's nodes into the DOM, leaving behind an empty `DocumentFragment`.

This interface is also of great use with Web components: [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) elements contain a `DocumentFragment` in their [HTMLTemplateElement.content](Web-API-HTMLTemplateElement-content--d461203e1c.md) property.

An empty `DocumentFragment` can be created using the [document.createDocumentFragment()](Web-API-Document-createDocumentFragment--cd99d9f6c5.md) method or the constructor.

## Performance

The performance benefit of `DocumentFragment` is often overstated. In fact, in some engines, using a `DocumentFragment` is slower than appending to the document in a loop as demonstrated in [this benchmark](https://jsbench.me/02l63eic9j/1). However, the difference between these examples is so marginal that it's better to optimize for readability than performance.

## Example

### HTML

```html
<ul></ul>
```

### JavaScript

```js
const ul = document.querySelector("ul");
const fruits = ["Apple", "Orange", "Banana", "Melon"];

const fragment = new DocumentFragment();

for (const fruit of fruits) {
  const li = document.createElement("li");
  li.textContent = fruit;
  fragment.append(li);
}

ul.append(fragment);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentFragment)
