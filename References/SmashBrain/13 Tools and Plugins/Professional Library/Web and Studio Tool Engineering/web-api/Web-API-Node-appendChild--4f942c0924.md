---
title: 'MDN — Node: appendChild() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/appendChild
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 525f463c8925a5b212cb05f7c0f5169c57d0cc49d4cefbee0857f788a53f4d62
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 450
---

# MDN — Node: appendChild() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/appendChild) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/appendchild/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/appendchild/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Node.appendChild`

## Reference text

The **`appendChild()`** method of the [Node](Web-API-Node--b814dc1657.md) interface adds a node to the end of the list of children of a specified parent node.

> [!NOTE]
> If the given child is a reference to an existing node in the document, `appendChild()` moves it from its current position to the new position.

If the given child is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), the entire contents of the [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) are moved into the child list of the specified parent node.

`appendChild()` returns the newly appended node, or if the child is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), the emptied fragment.

> [!NOTE]
> Unlike this method, the [Element.append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append) method supports multiple arguments and appending strings. You can prefer using it if your node is an element.

## Syntax

```js-nolint
appendChild(child)
```

### Parameters

- `child`
  - : The node to append to the given parent node (commonly an element).

### Return value

A [Node](Web-API-Node--b814dc1657.md) that is the appended child (`child`), except when `child` is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), in which case the empty [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) is returned.

### Exceptions

- `HierarchyRequestError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown when the constraints of the DOM tree are violated, that is if one of the following cases occurs:
    - If the parent of `child` is not a [Document](Web-API-Document--50ea3a2869.md), [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), or an [Element](Web-API-Element--269bf6482f.md).
    - If the insertion of `child` would lead to a cycle, that is if `child` is an ancestor of the node.
    - If `child` is not a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), a [DocumentType](Web-API-DocumentType--ba83bc53a0.md), an [Element](Web-API-Element--269bf6482f.md), or a [CharacterData](Web-API-CharacterData--b062658bac.md).
    - If the current node is a [Text](Web-API-Text--2792566aeb.md), and its parent is a [Document](Web-API-Document--50ea3a2869.md).
    - If the current node is a [DocumentType](Web-API-DocumentType--ba83bc53a0.md) and its parent is _not_ a [Document](Web-API-Document--50ea3a2869.md), as a _doctype_ should always be a direct descendant of a _document_.
    - If the parent of the node is a [Document](Web-API-Document--50ea3a2869.md) and `child` is a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) with more than one [Element](Web-API-Element--269bf6482f.md) child, or that has a [Text](Web-API-Text--2792566aeb.md) child.
    - If the insertion of `child` would lead to [Document](Web-API-Document--50ea3a2869.md) with more than one [Element](Web-API-Element--269bf6482f.md) as child.

## Description

If the given child is a reference to an existing node in the document, `appendChild()` moves it from its current position to the new position — there is no requirement to remove the node from its parent
node before appending it to some other node. This means that a node can't be in two points of the document simultaneously. The [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md) method can be used to make a copy of the node before appending it under the new parent. Copies made with `cloneNode` are not automatically kept in sync.

`appendChild()` returns the newly appended node, instead of the parent node. This means you can append the new node as soon as it's created without losing reference to it:

```js
const paragraph = document.body.appendChild(document.createElement("p"));
// You can append more elements to the paragraph later
```

On the other hand, you cannot use `appendChild()` in a [fluent API](https://en.wikipedia.org/wiki/Fluent_interface) fashion (like jQuery).

```js example-bad
// This doesn't append three paragraphs:
// the three elements will be nested instead of siblings
document.body
  .appendChild(document.createElement("p"))
  .appendChild(document.createElement("p"))
  .appendChild(document.createElement("p"));
```

## Example

### Append a paragraph to the body

```js
// Create a new paragraph element, and append it to the end of the document body
const p = document.createElement("p");
document.body.appendChild(p);
```

### Creating a nested DOM structure

In this example, we attempt to create a nested DOM structure using as few temporary variables as possible.

```js
const fragment = document.createDocumentFragment();
const li = fragment
  .appendChild(document.createElement("section"))
  .appendChild(document.createElement("ul"))
  .appendChild(document.createElement("li"));
li.textContent = "hello world";

document.body.appendChild(fragment);
```

It generates the following DOM tree:

```html
<section>
  <ul>
    <li>hello world</li>
  </ul>
</section>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/appendChild)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/appendChild)

## See also

- [Node.removeChild()](Web-API-Node-removeChild--aabdaded22.md)
- [Node.replaceChild()](Web-API-Node-replaceChild--9fb0169ee0.md)
- [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md)
- [Node.hasChildNodes()](https://developer.mozilla.org/en-US/docs/Web/API/Node/hasChildNodes)
- [Element.insertAdjacentElement()](Web-API-Element-insertAdjacentElement--778247ff7c.md)
- [Element.append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append)
