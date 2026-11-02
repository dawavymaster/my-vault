---
title: MDN — TreeWalker
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4fcf0333755d4e1dfd74927f46896d82cefd69f592a6be654f22ee94d703ddd7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 507
---

# MDN — TreeWalker

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: createTreeWalker() method](Web-API-Document-createTreeWalker--df3764319c.md) · [Node](Web-API-Node--b814dc1657.md) · [NodeIterator](Web-API-NodeIterator--7dfaf734bb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/treewalker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/treewalker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TreeWalker`

## Reference text

The **`TreeWalker`** object represents the nodes of a document subtree and a position within them.

A `TreeWalker` can be created using the [Document.createTreeWalker()](Web-API-Document-createTreeWalker--df3764319c.md) method.

## Instance properties

_This interface doesn't inherit any property._

- [TreeWalker.root](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/root) *[read-only]*
  - : Returns the root [Node](Web-API-Node--b814dc1657.md) as specified when the `TreeWalker` was created.
- [TreeWalker.whatToShow](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/whatToShow) *[read-only]*
  - : Returns an `unsigned long` which is a bitmask made of constants describing the types of [Node](Web-API-Node--b814dc1657.md) that must be presented. Non-matching nodes are skipped, but their children may be included, if relevant.
- [TreeWalker.filter](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/filter) *[read-only]*
  - : Returns the `NodeFilter` associated with this `TreeWalker` used to select the relevant nodes.
- [TreeWalker.currentNode](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/currentNode)
  - : Is the [Node](Web-API-Node--b814dc1657.md) on which the `TreeWalker` is currently pointing at.

## Instance methods

_This interface doesn't inherit any method._

> [!NOTE]
> In the context of a `TreeWalker`, a node is _visible_ if it exists in the logical view determined by the `whatToShow` and `filter` parameter arguments. (Whether or not the node is visible on the screen is irrelevant.)

- [TreeWalker.parentNode()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/parentNode)
  - : Moves the current [Node](Web-API-Node--b814dc1657.md) to the first _visible_ ancestor node in the document order, and returns the found node. It also moves the current node to this one. If no such node exists, or if it is before that the _root node_ defined at the object construction, returns `null` and the current node is not changed.
- [TreeWalker.firstChild()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/firstChild)
  - : Moves the current [Node](Web-API-Node--b814dc1657.md) to the first _visible_ child of the current node, and returns the found child. It also moves the current node to this child. If no such child exists, returns `null` and the current node is not changed. Note that the node returned by `firstChild()` is dependent on the value of `whatToShow` set during instantiation of the `TreeWalker` object. Assuming the following HTML tree, and if you set the `whatToShow` to `NodeFilter.SHOW_ALL` a call to `firstChild()` will return a `Text` node and not an `HTMLDivElement` object.

    ```html
    <!doctype html>
    <html lang="en">
      <head>
        <title>Demo</title>
      </head>
      <body>
        <div id="container"></div>
      </body>
    </html>
    ```

    ```js
    let walker = document.createTreeWalker(document.body, NodeFilter.SHOW_ALL);
    let node = walker.firstChild(); // nodeName: "#text"
    ```

    But if we do:

    ```js
    let walker = document.createTreeWalker(
      document.body,
      NodeFilter.SHOW_ELEMENT,
    );
    let node = walker.firstChild(); // nodeName: "DIV"
    ```

    The same applies to `nextSibling()`, `previousSibling()`, `firstChild()` and `lastChild()`

- [TreeWalker.lastChild()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/lastChild)
  - : Moves the current [Node](Web-API-Node--b814dc1657.md) to the last _visible_ child of the current node, and returns the found child. It also moves the current node to this child. If no such child exists, `null` is returned and the current node is not changed.
- [TreeWalker.previousSibling()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/previousSibling)
  - : Moves the current [Node](Web-API-Node--b814dc1657.md) to its previous sibling, if any, and returns the found sibling. If there is no such node, return `null` and the current node is not changed.
- [TreeWalker.nextSibling()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/nextSibling)
  - : Moves the current [Node](Web-API-Node--b814dc1657.md) to its next sibling, if any, and returns the found sibling. If there is no such node, `null` is returned and the current node is not changed.
- [TreeWalker.previousNode()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/previousNode)
  - : Moves the current [Node](Web-API-Node--b814dc1657.md) to the previous _visible_ node in the document order, and returns the found node. It also moves the current node to this one. If no such node exists, or if it is before that the _root node_ defined at the object construction, returns `null` and the current node is not changed.
- [TreeWalker.nextNode()](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/nextNode)
  - : Moves the current [Node](Web-API-Node--b814dc1657.md) to the next _visible_ node in the document order, and returns the found node. It also moves the current node to this one. If no such node exists, returns `null` and the current node is not changed.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker)

## See also

- The creator method: [Document.createTreeWalker()](Web-API-Document-createTreeWalker--df3764319c.md).
- Related interface: [NodeIterator](Web-API-NodeIterator--7dfaf734bb.md).
