---
title: 'MDN — Node: childNodes property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/childNodes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7fa6485e1e6e50d4c790284f84a6e1e674145ebf79c1bae3aa38c4427281c8c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — Node: childNodes property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: firstChild property](Web-API-Node-firstChild--937c463083.md) · [Node: nextSibling property](Web-API-Node-nextSibling--8e6a68df24.md) · [Node: previousSibling property](Web-API-Node-previousSibling--988e996f85.md) · [NodeList](Web-API-NodeList--2c2c092e66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/childNodes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/childnodes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/childnodes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Node.childNodes`

## Reference text

The read-only **`childNodes`** property of the [Node](Web-API-Node--b814dc1657.md) interface returns a live
[NodeList](Web-API-NodeList--2c2c092e66.md) of child [nodes](Web-API-Node--b814dc1657.md) of the given element where
the first child node is assigned index `0`. Child nodes include elements, text and
comments.

> [!NOTE]
> The [NodeList](Web-API-NodeList--2c2c092e66.md) being live means that its content is changed each time
> new children are added or removed.
>
> Browsers insert text nodes into a document to represent whitespace in the source markup.
> Therefore a node obtained, for example, using `Node.childNodes[0]`
> may refer to a whitespace text node rather than the actual element the author intended to get.
>
> See [Working with whitespace in the DOM](../web-css/Web-CSS-Guides-Text-Whitespace--f739860ad3.md) for more information.

The items in the collection of nodes are objects, not strings. To get data from node
objects, use their properties. For example, to get the name of the first
childNode, you can use `elementNodeReference.childNodes[0].nodeName`.

The [document](Web-API-Document--50ea3a2869.md) object itself has two children: the Doctype declaration and the
root element, typically referred to as `documentElement`. In HTML
documents the latter is the [html](../web-html/Web-HTML-Reference-Elements-html--8e0215d858.md) element.

It is important to keep in mind that `childNodes` includes _all_ child nodes,
including non-element nodes like text and comment.
To get a collection containing only elements, use [Element.children](https://developer.mozilla.org/en-US/docs/Web/API/Element/children) instead.

## Value

A live [NodeList](Web-API-NodeList--2c2c092e66.md) containing the children of the node.

> [!NOTE]
> Several calls to `childNodes` return the _same_ [NodeList](Web-API-NodeList--2c2c092e66.md).

## Examples

### Simple usage

```js
// Note that para is an object reference to a <p> element

// First check that the element has child nodes
if (para.hasChildNodes()) {
  let children = para.childNodes;

  for (const node of children) {
    // Do something with each child as children[i]
    // NOTE: List is live! Adding or removing children will change the list's `length`
  }
}
```

### Remove all children from a node

```js
// This is one way to remove all children from a node
// box is an object reference to an element
while (box.firstChild) {
  // The list is LIVE so it will re-index each call
  box.removeChild(box.firstChild);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/childNodes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/childNodes)

## See also

- [Node.firstChild](Web-API-Node-firstChild--937c463083.md)
- [Node.lastChild](https://developer.mozilla.org/en-US/docs/Web/API/Node/lastChild)
- [Node.nextSibling](Web-API-Node-nextSibling--8e6a68df24.md)
- [Node.previousSibling](Web-API-Node-previousSibling--988e996f85.md)
- [Element.children](https://developer.mozilla.org/en-US/docs/Web/API/Element/children)
