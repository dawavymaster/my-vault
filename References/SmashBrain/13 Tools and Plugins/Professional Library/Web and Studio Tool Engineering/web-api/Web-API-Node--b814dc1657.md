---
title: MDN — Node
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f3845d59d578e99785e0827df1e5658f0639068595ad94c3313fc8f73e1db393
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1078
---

# MDN — Node

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Node`

## Reference text

The [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) **`Node`** interface is an abstract base
class upon which many other DOM API objects are based, thus letting those object types
be used similarly and often interchangeably. As an abstract class, there is
no such thing as a plain `Node` object. All objects that implement
`Node` functionality are based on one of its subclasses. Most notable are
[Document](Web-API-Document--50ea3a2869.md), [Element](Web-API-Element--269bf6482f.md), and [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md).

In addition, every kind of DOM node is represented by an interface based on
`Node`. These include [Attr](Web-API-Attr--cccf5b5864.md), [CharacterData](Web-API-CharacterData--b062658bac.md)
(which [Text](Web-API-Text--2792566aeb.md), [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection) and
[ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) are all based on), and [DocumentType](Web-API-DocumentType--ba83bc53a0.md).

In some cases, a particular feature of the base `Node` interface may not
apply to one of its child interfaces; in that case, the inheriting node may
return `null` or throw an exception, depending on circumstances. For example,
attempting to add children to a node type that cannot have children will throw an
exception.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node)

## Instance properties

_In addition to the properties below, `Node` inherits properties from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)_.

- [Node.baseURI](Web-API-Node-baseURI--386fa301b5.md) *[read-only]*
  - : Returns a string representing the base URL of the document
    containing the `Node`.
- [Node.childNodes](Web-API-Node-childNodes--569be46329.md) *[read-only]*
  - : Returns a live [NodeList](Web-API-NodeList--2c2c092e66.md) containing all the children of this node
    (including elements, text and comments). [NodeList](Web-API-NodeList--2c2c092e66.md) being live means that
    if the children of the `Node` change, the [NodeList](Web-API-NodeList--2c2c092e66.md) object is
    automatically updated.
- [Node.firstChild](Web-API-Node-firstChild--937c463083.md) *[read-only]*
  - : Returns a `Node` representing the first direct child node of the node,
    or `null` if the node has no child.
- [Node.isConnected](https://developer.mozilla.org/en-US/docs/Web/API/Node/isConnected) *[read-only]*
  - : A boolean indicating whether or not the Node is connected (directly or indirectly)
    to the context object, e.g., the [Document](Web-API-Document--50ea3a2869.md) object in the case of the
    normal DOM, or the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) in the case of a shadow DOM.
- [Node.lastChild](https://developer.mozilla.org/en-US/docs/Web/API/Node/lastChild) *[read-only]*
  - : Returns a `Node` representing the last direct child node of the node,
    or `null` if the node has no child.
- [Node.nextSibling](Web-API-Node-nextSibling--8e6a68df24.md) *[read-only]*
  - : Returns a `Node` representing the next node in the tree, or
    `null` if there isn't such node.
- [Node.nodeName](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeName) *[read-only]*
  - : Returns a string containing the name of the `Node`. The
    structure of the name will differ with the node type. E.g. An
    [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) will contain the name of the corresponding tag, like
    `'AUDIO'` for an [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md), a [Text](Web-API-Text--2792566aeb.md)
    node will have the `'#text'` string, or a [Document](Web-API-Document--50ea3a2869.md) node will
    have the `'#document'` string.
- [Node.nodeType](Web-API-Node-nodeType--84db99d461.md) *[read-only]*
  - : Returns an `unsigned short` representing the type of the node. Possible
    values are:

    | Name                          | Value |
    | ----------------------------- | ----- |
    | `ELEMENT_NODE`                | `1`   |
    | `ATTRIBUTE_NODE`              | `2`   |
    | `TEXT_NODE`                   | `3`   |
    | `CDATA_SECTION_NODE`          | `4`   |
    | `PROCESSING_INSTRUCTION_NODE` | `7`   |
    | `COMMENT_NODE`                | `8`   |
    | `DOCUMENT_NODE`               | `9`   |
    | `DOCUMENT_TYPE_NODE`          | `10`  |
    | `DOCUMENT_FRAGMENT_NODE`      | `11`  |

- [Node.nodeValue](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeValue)
  - : Returns / Sets the value of the current node.
- [Node.ownerDocument](https://developer.mozilla.org/en-US/docs/Web/API/Node/ownerDocument) *[read-only]*
  - : Returns the [Document](Web-API-Document--50ea3a2869.md) that this node belongs to. If the node is itself
    a document, returns `null`.
- [Node.parentNode](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode) *[read-only]*
  - : Returns a `Node` that is the parent of this node. If there is no such
    node — for example, if this node is the top of the tree, or if it doesn't participate in a tree —
    this property returns `null`.
- [Node.parentElement](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentElement) *[read-only]*
  - : Returns an [Element](Web-API-Element--269bf6482f.md) that is the parent of this node. If the node has
    no parent, or if that parent is not an [Element](Web-API-Element--269bf6482f.md), this property returns
    `null`.
- [Node.previousSibling](Web-API-Node-previousSibling--988e996f85.md) *[read-only]*
  - : Returns a `Node` representing the previous node in the tree, or
    `null` if there isn't such node.
- [Node.textContent](Web-API-Node-textContent--bc984df7ef.md)
  - : Returns / Sets the textual content of an element and all its descendants.

## Instance methods

_In addition to the methods below, `Node` inherits methods from its parent, [EventTarget](Web-API-EventTarget--2559768534.md)._

- [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md)
  - : Adds the specified `childNode` argument as the last child to the current node.
    If the argument referenced an existing node on the DOM tree, the node will be detached
    from its current position and attached at the new position.
- [Node.cloneNode()](Web-API-Node-cloneNode--b6cfc0a660.md)
  - : Clone a `Node`, and optionally, all of its contents. By default, it
    clones the content of the node.
- [Node.compareDocumentPosition()](Web-API-Node-compareDocumentPosition--4be0084d97.md)
  - : Compares the position of the current node against another node in any other document.
- [Node.contains()](https://developer.mozilla.org/en-US/docs/Web/API/Node/contains)
  - : Returns `true` or `false` value indicating whether or not a node is a
    descendant of the calling node.
- [Node.getRootNode()](Web-API-Node-getRootNode--5ba841a814.md)
  - : Returns the context object's root which optionally includes the shadow root if it is available.
- [Node.hasChildNodes()](https://developer.mozilla.org/en-US/docs/Web/API/Node/hasChildNodes)
  - : Returns a boolean value indicating whether or not the element has any child nodes.
- [Node.insertBefore()](Web-API-Node-insertBefore--2ad499840a.md)
  - : Inserts a `Node` before the reference node as a child of a specified
    parent node.
- [Node.isDefaultNamespace()](Web-API-Node-isDefaultNamespace--7e8ba7366a.md)
  - : Accepts a namespace URI as an argument and returns a boolean value with a
    value of `true` if the namespace is the default namespace on the given node
    or `false` if not.
- [Node.isEqualNode()](Web-API-Node-isEqualNode--7b37a67b16.md)
  - : Returns a boolean value which indicates whether or not two nodes are of the
    same type and all their defining data points match.
- [Node.isSameNode()](https://developer.mozilla.org/en-US/docs/Web/API/Node/isSameNode)
  - : Returns a boolean value indicating whether or not the two nodes are
    the same (that is, they reference the same object).
- [Node.lookupPrefix()](Web-API-Node-lookupPrefix--0ac1a7e28d.md)
  - : Returns a string containing the prefix for a given namespace URI,
    if present, and `null` if not. When multiple prefixes are possible, the
    result is implementation-dependent.
- [Node.lookupNamespaceURI()](Web-API-Node-lookupNamespaceURI--1b1e7f97ea.md)
  - : Accepts a prefix and returns the namespace URI associated with it on the given node
    if found (and `null` if not). Supplying `null` for the prefix
    will return the default namespace.
- [Node.normalize()](https://developer.mozilla.org/en-US/docs/Web/API/Node/normalize)
  - : Clean up all the text nodes under this element (merge adjacent, remove empty).
- [Node.removeChild()](Web-API-Node-removeChild--aabdaded22.md)
  - : Removes a child node from the current element, which must be a child of the current
    node.
- [Node.replaceChild()](Web-API-Node-replaceChild--9fb0169ee0.md)
  - : Replaces one child `Node` of the current one with the second one given
    in parameter.

## Events

- [selectstart](https://developer.mozilla.org/en-US/docs/Web/API/Node/selectstart_event)
  - : Fires when the user starts a new selection in this node.

## Examples

### Remove all children nested within a node

This function remove each first child of an element, until there are none left.

```js
function removeAllChildren(element) {
  while (element.firstChild) {
    element.removeChild(element.firstChild);
  }
}
```

Using this function is a single call. Here we empty the body of the document:

```js
removeAllChildren(document.body);
```

An alternative could be to set the textContent to the empty string: `document.body.textContent = ""`.

### Recurse through child nodes

The following function recursively calls a callback function for each node contained by
a root node (including the root itself):

```js
function eachNode(rootNode, callback) {
  if (!callback) {
    const nodes = [];
    eachNode(rootNode, (node) => {
      nodes.push(node);
    });
    return nodes;
  }

  if (callback(rootNode) === false) {
    return false;
  }

  if (rootNode.hasChildNodes()) {
    for (const node of rootNode.childNodes) {
      if (eachNode(node, callback) === false) {
        return;
      }
    }
  }
}
```

The function recursively calls a function for each descendant node of
`rootNode` (including the root itself).

If `callback` is omitted, the function returns an
[Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instead, which contains `rootNode` and all
nodes contained within.

If `callback` is provided, and it returns
`false` when called, the current recursion level is aborted, and the function
resumes execution at the last parent's level. This can be used to abort loops once a
node has been found (such as searching for a text node which contains a certain string).

The function has two parameters:

- `rootNode`
  - : The `Node` object whose descendants will be recursed through.
- `callback` *[optional]*
  - : An optional callback [function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) that
    receives a `Node` as its only argument. If omitted, `eachNode`
    returns an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of every node contained within
    `rootNode` (including the root itself).

The following demonstrates a real-world use of the `eachNode()` function:
searching for text on a web-page.

We use a wrapper function named `grep` to do the searching:

```js
function grep(parentNode, pattern) {
  let matches = [];
  let endScan = false;

  eachNode(parentNode, (node) => {
    if (endScan) {
      return false;
    }

    // Ignore anything which isn't a text node
    if (node.nodeType !== Node.TEXT_NODE) {
      return;
    }

    if (typeof pattern === "string" && node.textContent.includes(pattern)) {
      matches.push(node);
    } else if (pattern.test(node.textContent)) {
      if (!pattern.global) {
        endScan = true;
        matches = node;
      } else {
        matches.push(node);
      }
    }
  });

  return matches;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node)
