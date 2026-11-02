---
title: 'MDN — Document: importNode() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/importNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1c1707d24871195b1fcaa035ef3aa4d0f20705a6487cc13003f3d7e8f3541039
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 342
---

# MDN — Document: importNode() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [HTMLTemplateElement: content property](Web-API-HTMLTemplateElement-content--d461203e1c.md) · [Node](Web-API-Node--b814dc1657.md) · [Node: appendChild() method](Web-API-Node-appendChild--4f942c0924.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/importNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/importnode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/importnode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.importNode`

## Reference text

The **`importNode()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface creates a copy of a [Node](Web-API-Node--b814dc1657.md) or [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) from another document, to be inserted into the current document later.

The imported node is not yet included in the document tree. To include it, you need to call an insertion method such as [appendChild()](Web-API-Node-appendChild--4f942c0924.md) or [insertBefore()](Web-API-Node-insertBefore--2ad499840a.md) with a node that _is_ currently in the document tree.

Unlike [document.adoptNode()](https://developer.mozilla.org/en-US/docs/Web/API/document/adoptNode), the original node is not removed from its original document. The imported node is a clone of the original.

The [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md) method also creates a copy of a node. The difference is that `importNode()` clones the node in the context of the calling document, whereas `cloneNode()` uses the document of the node being cloned. The document context determines the [CustomElementRegistry](Web-API-CustomElementRegistry--9b36c8b90f.md) for constructing any custom elements. For this reason, to clone nodes to be used in another document, use `importNode()` on the target document. The [HTMLTemplateElement.content](Web-API-HTMLTemplateElement-content--d461203e1c.md) is owned by a separate document, so it should also be cloned using `document.importNode()` so that custom element descendants are constructed using the definitions in the current document. See the [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md) page's examples for more details.

## Syntax

```js-nolint
importNode(externalNode)
importNode(externalNode, deep)
```

### Parameters

- `externalNode`
  - : The external [Node](Web-API-Node--b814dc1657.md) or [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) to import into
    the current document.
- `deep` *[optional]*
  - : A boolean flag, whose default value is `false`,
    which controls whether to include the entire DOM subtree
    of the `externalNode` in the import.
    - If `deep` is set to `true`, then
      `externalNode` and all of its descendants are copied.
    - If `deep` is set to `false`, then only
      `externalNode` is imported — the new node has no children.

### Return value

The copied `importedNode` in the scope of the importing document.

> [!NOTE]
> `importedNode`'s [Node.parentNode](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode) is `null`, since it has not yet been inserted into the document tree!

## Examples

### Using importNode()

```js
const iframe = document.querySelector("iframe");
const oldNode = iframe.contentWindow.document.getElementById("myNode");
const newNode = document.importNode(oldNode, true);
document.getElementById("container").appendChild(newNode);
```

## Notes

Before they can be inserted into the current document, nodes from external documents should either be:

- cloned using `document.importNode()`; or
- adopted using [document.adoptNode()](https://developer.mozilla.org/en-US/docs/Web/API/document/adoptNode).

> [!NOTE]
> Although Firefox doesn't currently enforce this rule, we encourage you to follow this rule for improved future compatibility.

For more on the [Node.ownerDocument](https://developer.mozilla.org/en-US/docs/Web/API/Node/ownerDocument) issues, see the W3C DOM FAQ.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/importNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/importNode)

## See also

- [document.adoptNode()](https://developer.mozilla.org/en-US/docs/Web/API/document/adoptNode), which behaves very similar to this method
- [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md)
- [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md)
