---
title: 'MDN — Document: createNodeIterator() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/createNodeIterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ff5174d8d397e06ee94ef38ce1d25fd54592febfccb960b22fbff32ef297e4b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — Document: createNodeIterator() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Element](Web-API-Element--269bf6482f.md) · [NodeIterator](Web-API-NodeIterator--7dfaf734bb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/createNodeIterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createnodeiterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createnodeiterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.createNodeIterator`

## Reference text

The **`Document.createNodeIterator()`** method returns a new [`NodeIterator`](Web-API-NodeIterator--7dfaf734bb.md) object.

## Syntax

```js-nolint
createNodeIterator(root)
createNodeIterator(root, whatToShow)
createNodeIterator(root, whatToShow, filter)
```

### Parameters

- `root`
  - : The root node at which to begin the [NodeIterator](Web-API-NodeIterator--7dfaf734bb.md)'s traversal.

- `whatToShow` *[optional]*
  - : An optional `unsigned long` representing a bitmask created by
    combining the constant properties of `NodeFilter`.
    It is a convenient way of filtering for certain types of node. It defaults to
    `0xFFFFFFFF` representing the `SHOW_ALL` constant.

    | Constant                                                 | Numerical value | Description                                       |
    | -------------------------------------------------------- | --------------- | ------------------------------------------------- |
    | `NodeFilter.SHOW_ALL`                                    | `0xFFFFFFFF`    | Shows all nodes.                                  |
    | `NodeFilter.SHOW_ATTRIBUTE`                              | `0x2`           | Shows [Attr](Web-API-Attr--cccf5b5864.md) nodes.                  |
    | `NodeFilter.SHOW_CDATA_SECTION`                          | `0x8`           | Shows [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection) nodes.          |
    | `NodeFilter.SHOW_COMMENT`                                | `0x80`          | Shows [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment) nodes.               |
    | `NodeFilter.SHOW_DOCUMENT`                               | `0x100`         | Shows [Document](Web-API-Document--50ea3a2869.md) nodes.              |
    | `NodeFilter.SHOW_DOCUMENT_FRAGMENT`                      | `0x400`         | Shows [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) nodes.      |
    | `NodeFilter.SHOW_DOCUMENT_TYPE`                          | `0x200`         | Shows [DocumentType](Web-API-DocumentType--ba83bc53a0.md) nodes.          |
    | `NodeFilter.SHOW_ELEMENT`                                | `0x1`           | Shows [Element](Web-API-Element--269bf6482f.md) nodes.               |
    | `NodeFilter.SHOW_ENTITY` *[deprecated]*           | `0x20`          | Legacy, no longer effective.                      |
    | `NodeFilter.SHOW_ENTITY_REFERENCE` *[deprecated]* | `0x10`          | Legacy, no longer effective.                      |
    | `NodeFilter.SHOW_NOTATION` *[deprecated]*         | `0x800`         | Legacy, no longer effective.                      |
    | `NodeFilter.SHOW_PROCESSING_INSTRUCTION`                 | `0x40`          | Shows [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) nodes. |
    | `NodeFilter.SHOW_TEXT`                                   | `0x4`           | Shows [Text](Web-API-Text--2792566aeb.md) nodes.                  |

    > [!NOTE]
    > The `NodeFilter.SHOW_ATTRIBUTE` constant is only effective when the root is an attribute node. Since the parent of any `Attr` node is always `null`, [TreeWalker.nextNode()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/nextNode) and [TreeWalker.previousNode()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/previousNode) will never return an `Attr` node. To traverse `Attr` nodes, use [Element.attributes](https://developer.mozilla.org/en-US/docs/Web/API/Element/attributes) instead.

- `filter` *[optional]*
  - : A callback function or an object with an `acceptNode()` method. The function or method will be called for each node in the subtree based at root which is accepted as included by the whatToShow flag to determine whether or not to include it in the list of iterable nodes. The method should return one of `NodeFilter.FILTER_ACCEPT`, `NodeFilter.FILTER_REJECT`, or `NodeFilter.FILTER_SKIP`. See the [Example](#examples).

    For `createNodeIterator`, the values `NodeFilter.FILTER_REJECT` and `NodeFilter.FILTER_SKIP` are equivalent. This node will not be included in the list of iterable nodes, but its children will continue to be iterated over.

### Return value

A new [`NodeIterator`](Web-API-NodeIterator--7dfaf734bb.md) object.

## Examples

```js
const nodeIterator = document.createNodeIterator(
  document.body,
  NodeFilter.SHOW_ELEMENT,
  (node) =>
    node.nodeName.toLowerCase() === "p"
      ? NodeFilter.FILTER_ACCEPT
      : NodeFilter.FILTER_REJECT,
);
const pars = [];
let currentNode;

while ((currentNode = nodeIterator.nextNode())) {
  pars.push(currentNode);
}
```

The same, but using an object with an `acceptNode()` method:

```js
const nodeIterator = document.createNodeIterator(
  document.body,
  NodeFilter.SHOW_ELEMENT,
  {
    acceptNode(node) {
      return node.nodeName.toLowerCase() === "p"
        ? NodeFilter.FILTER_ACCEPT
        : NodeFilter.FILTER_REJECT;
    },
  },
);
const pars = [];
let currentNode;

while ((currentNode = nodeIterator.nextNode())) {
  pars.push(currentNode);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createNodeIterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createNodeIterator)
