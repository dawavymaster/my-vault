---
title: MDN — NodeIterator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5b5b83c5156c7ef48e903eb60bad878e1317fabe478fabf25253a2e5fc42cfa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — NodeIterator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createNodeIterator() method](Web-API-Document-createNodeIterator--5b847ec6f7.md) · [Node](Web-API-Node--b814dc1657.md) · [TreeWalker](Web-API-TreeWalker--efdab2ee5f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/nodeiterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/nodeiterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.NodeIterator`

## Reference text

The **`NodeIterator`** interface represents an iterator to traverse nodes of a DOM subtree in document order.

A `NodeIterator` can be created using the [Document.createNodeIterator()](Web-API-Document-createNodeIterator--5b847ec6f7.md) method, as follows:

```js
const nodeIterator = document.createNodeIterator(root, whatToShow, filter);
```

## Instance properties

_This interface doesn't inherit any property._

- [NodeIterator.root](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/root) *[read-only]*
  - : Returns a [Node](Web-API-Node--b814dc1657.md) representing the root node, as specified when the
    `NodeIterator` was created.
- [NodeIterator.whatToShow](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/whatToShow) *[read-only]*
  - : Returns an `unsigned long` bitmask that describes the types of [Node](Web-API-Node--b814dc1657.md)
    to be matched. Non-matching nodes are skipped, but relevant child nodes may be included.
- [NodeIterator.filter](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/filter) *[read-only]*
  - : Returns a `NodeFilter` used to select the relevant nodes.
- [NodeIterator.referenceNode](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/referenceNode) *[read-only]*
  - : Returns the [Node](Web-API-Node--b814dc1657.md) to which the iterator is anchored.
- [NodeIterator.pointerBeforeReferenceNode](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/pointerBeforeReferenceNode) *[read-only]*
  - : Returns a boolean indicating whether or not the `NodeIterator` is anchored _before_ the [NodeIterator.referenceNode](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/referenceNode). If `false`, it indicates that the iterator is anchored _after_ the reference node.

## Instance methods

_This interface doesn't inherit any method._

- [NodeIterator.detach()](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/detach) *[deprecated]*
  - : This is a legacy method, and no longer has any effect. Previously it served to mark a
    `NodeIterator` as disposed, so it could be reclaimed by garbage collection.
- [NodeIterator.previousNode()](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/previousNode)
  - : Returns the previous [Node](Web-API-Node--b814dc1657.md) in the document, or `null` if there are none.
- [NodeIterator.nextNode()](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator/nextNode)
  - : Returns the next [Node](Web-API-Node--b814dc1657.md) in the document, or `null` if there are none.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/NodeIterator)

## See also

- The creator method: [Document.createNodeIterator()](Web-API-Document-createNodeIterator--5b847ec6f7.md).
- Related interface: [TreeWalker](Web-API-TreeWalker--efdab2ee5f.md)
