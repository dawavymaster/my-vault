---
title: MDN — Anatomy of the DOM
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Anatomy_of_the_DOM
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fe0cebea4bbab296fbaed14819344e92e3fddd77f15bd8e126ef4e6e0f3bdcf2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2508
---

# MDN — Anatomy of the DOM

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Anatomy_of_the_DOM) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_object_model/anatomy_of_the_dom/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document_object_model/anatomy_of_the_dom/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — DOM](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/Anatomy_of_the_DOM)

The DOM represents an XML or HTML document as a tree. This page introduces the basic structure of the DOM tree and the various properties and methods used to navigate it.

To begin with, we need to introduce some concepts related to trees. A tree is a data structure made up of _nodes_. Each node holds some _data_. The nodes are organized in a hierarchical way—every node has a single _parent node_ (except for the root node, which has no parent), and an ordered list of zero or more _child nodes_. Now we can define the following:

- A node with no parent is called the _root_ of the tree.
- A node with no children is called a _leaf_.
- Nodes that share the same parent are called _siblings_. Siblings belong to the same child node list of their parent, so they have a well-defined order.
- If we can go from node A to node B by repeatedly following parent links, then A is a _descendant_ of B, and B is an _ancestor_ of A.
- Nodes in a tree are listed in _tree order_ by first listing the node itself, then recursively listing each of its child nodes in order (preorder, depth-first traversal).

And here are a few important properties of trees:

- Every node is associated with a unique root node.
- If node A is the parent of node B, then node B is a child of node A.
- Cycles are not allowed: no node can be an ancestor or descendant of itself.

## The Node interface and its subclasses

All nodes in the DOM are represented by objects that implement the [Node](Web-API-Node--b814dc1657.md) interface. The `Node` interface embodies many of the previously defined concepts:

- The [parentNode](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode) property returns the parent node, or `null` if the node has no parent.
- The [childNodes](Web-API-Node-childNodes--569be46329.md) property returns a [NodeList](Web-API-NodeList--2c2c092e66.md) of the child nodes. The [firstChild](Web-API-Node-firstChild--937c463083.md) and [lastChild](https://developer.mozilla.org/en-US/docs/Web/API/Node/lastChild) properties return the first and last elements of this list, respectively, or `null` if there are no children.
- The [getRootNode()](Web-API-Node-getRootNode--5ba841a814.md) method returns the root of the tree that contains the node, by repeatedly following parent links.
- The [hasChildNodes()](https://developer.mozilla.org/en-US/docs/Web/API/Node/hasChildNodes) method returns `true` if it has any child nodes, i.e., it is not a leaf.
- The [previousSibling](Web-API-Node-previousSibling--988e996f85.md) and [nextSibling](Web-API-Node-nextSibling--8e6a68df24.md) properties return the previous and next sibling nodes, respectively, or `null` if there is no such sibling.
- The [contains()](https://developer.mozilla.org/en-US/docs/Web/API/Node/contains) method returns `true` if a given node is a descendant of the node.
- The [compareDocumentPosition()](Web-API-Node-compareDocumentPosition--4be0084d97.md) method compares two nodes by tree order. The [Comparing nodes](#comparing_nodes) section discusses this method in more detail.

You rarely work with plain `Node` objects—instead, all objects in the DOM implement one of the interfaces that inherit from `Node`, which represent additional semantics in the document. The node types restrict what data they contain, and what children types are valid. Consider how the following HTML document is represented in the DOM:

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width" />
    <title>Document</title>
  </head>
  <body>
    <h1>Hello, world!</h1>
    <p>This is a paragraph.</p>
  </body>
</html>
```

It produces the following DOM tree:

[Source image: The DOM tree of the previous HTML document](https://developer.mozilla.org/shared-assets/images/diagrams/api/dom/tree-structure.svg)

The root of this DOM tree is a [Document](Web-API-Document--50ea3a2869.md) node, which represents the entire document. This node is exposed globally as the [document](https://developer.mozilla.org/en-US/docs/Web/API/Window/document) variable. This node has two important child nodes:

- An optional [DocumentType](Web-API-DocumentType--ba83bc53a0.md) node representing the [doctype](https://developer.mozilla.org/en-US/docs/Glossary/doctype) declaration. In our case, there is one. This node is also accessible via the [doctype](https://developer.mozilla.org/en-US/docs/Web/API/Document/doctype) property of the `Document` node.
- An optional [Element](Web-API-Element--269bf6482f.md) node representing the root element. For HTML documents (such as our case), this is typically the [HTMLHtmlElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHtmlElement). For SVG documents, this is typically the [SVGSVGElement](Web-API-SVGSVGElement--c7b0305e60.md). This node is also accessible via the [documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement) property of the `Document` node.

The `DocumentType` node is always a leaf node. The `Element` node is where most of the document content is represented. Each element under it, such as [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md), [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md), and [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), is also represented by an `Element` node. In fact, each is a subclass of `Element` specific to that tag name, defined in the HTML specification, such as [HTMLHeadElement](https://developer.mozilla.org/en-US/docs/Web/API/HTMLHeadElement) and [HTMLBodyElement](Web-API-HTMLBodyElement--5a8559ca30.md), with additional properties and methods to represent the semantics of that element, but here we focus on the common behaviors of the DOM. The `Element` nodes can have other `Element` nodes as children, representing nested elements. For example, the [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) element has three children: two [meta](../web-html/Web-HTML-Reference-Elements-meta--bd56857722.md) elements and a [title](../web-html/Web-HTML-Reference-Elements-title--b784dd339b.md) element. Additionally, elements can also have [Text](Web-API-Text--2792566aeb.md) nodes and [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection) nodes as children, representing text content. For example, the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element has a single child, a `Text` node containing the string "This is a paragraph.". `Text` nodes and `CDATASection` nodes are always leaf nodes.

All nodes that can have children ([Document](Web-API-Document--50ea3a2869.md), [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), and [Element](Web-API-Element--269bf6482f.md)) allow two types of children: [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment) and [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) nodes. These nodes are always leaf nodes.

Each element, in addition to having child nodes, can also have attributes, represented as [Attr](Web-API-Attr--cccf5b5864.md) nodes. `Attr` extend the `Node` interface, but they are not part of the main tree structure, because they are not the child of any node and their parent node is `null`. Instead, they are stored in a separate named node map, accessible via the [attributes](https://developer.mozilla.org/en-US/docs/Web/API/Element/attributes) property of the `Element` node.

The `Node` interface defines a [nodeType](Web-API-Node-nodeType--84db99d461.md) property that indicates the type of the node. To summarize, we introduced the following node types:

| Node type                            | `nodeType` value                       | Valid children (besides `Comment` and `ProcessingInstruction`)           |
| ------------------------------------ | -------------------------------------- | ------------------------------------------------------------------------ |
| [Document](Web-API-Document--50ea3a2869.md)              | `Node.DOCUMENT_NODE` (9)               | [DocumentType](Web-API-DocumentType--ba83bc53a0.md), [Element](Web-API-Element--269bf6482f.md)                      |
| [DocumentType](Web-API-DocumentType--ba83bc53a0.md)          | `Node.DOCUMENT_TYPE_NODE` (10)         | None                                                                     |
| [Element](Web-API-Element--269bf6482f.md)               | `Node.ELEMENT_NODE` (1)                | [Element](Web-API-Element--269bf6482f.md), [Text](Web-API-Text--2792566aeb.md), [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection) |
| [Text](Web-API-Text--2792566aeb.md)                  | `Node.TEXT_NODE` (3)                   | None                                                                     |
| [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection)          | `Node.CDATA_SECTION_NODE` (4)          | None                                                                     |
| [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment)               | `Node.COMMENT_NODE` (8)                | None                                                                     |
| [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) | `Node.PROCESSING_INSTRUCTION_NODE` (7) | None                                                                     |
| [Attr](Web-API-Attr--cccf5b5864.md)                  | `Node.ATTRIBUTE_NODE` (2)              | None                                                                     |

> [!NOTE]
> You may notice we skipped some node types here. The `Node.ENTITY_REFERENCE_NODE` (5), `Node.ENTITY_NODE` (6), and `Node.NOTATION_NODE` (12) values are no longer used, while the `Node.DOCUMENT_FRAGMENT_NODE` (11) value will be introduced in [Building and updating the DOM tree](Web-API-Document_Object_Model-Building_and_updating_the_DOM_tree--54382005ec.md).

## Data of each node

Each node type has its own way of representing the data it holds. The `Node` interface itself defines three properties related to data, summarized in the following table:

| Node type                            | [nodeName](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeName)             | [nodeValue](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeValue) | [textContent](Web-API-Node-textContent--bc984df7ef.md)               |
| ------------------------------------ | ---------------------------------------------------- | ------------------------------------------ | ------------------------------------------------------------ |
| [Document](Web-API-Document--50ea3a2869.md)              | `"#document"`                                        | `null`                                     | `null`                                                       |
| [DocumentType](Web-API-DocumentType--ba83bc53a0.md)          | Its [`name`](#documenttype) (e.g., `"html"`)         | `null`                                     | `null`                                                       |
| [Element](Web-API-Element--269bf6482f.md)               | Its [`tagName`](#element) (e.g., `"HTML"`, `"BODY"`) | `null`                                     | Concatenation of all its text node descendants in tree order |
| [Text](Web-API-Text--2792566aeb.md)                  | `"#text"`                                            | Its [`data`](#characterdata)               | Its [`data`](#characterdata)                                 |
| [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection)          | `"#cdata-section"`                                   | Its [`data`](#characterdata)               | Its [`data`](#characterdata)                                 |
| [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment)               | `"#comment"`                                         | Its [`data`](#characterdata)               | Its [`data`](#characterdata)                                 |
| [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) | Its [`target`](#characterdata)                       | Its [`data`](#characterdata)               | Its [`data`](#characterdata)                                 |
| [Attr](Web-API-Attr--cccf5b5864.md)                  | Its [`name`](#attr)                                  | Its [`value`](#attr)                       | Its [`value`](#attr)                                         |

### Document

The `Document` node does not hold any data itself, so its `nodeValue` and `textContent` are always `null`. Its `nodeName` is always `"#document"`.

The `Document` does define some metadata about the document, coming from the environment (for example, the HTTP response that served the document):

- The [URL](https://developer.mozilla.org/en-US/docs/Web/API/Document/URL) and [documentURI](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentURI) properties return the document's URL.
- The [characterSet](https://developer.mozilla.org/en-US/docs/Web/API/Document/characterSet) property returns the character encoding used by the document, such as `"UTF-8"`.
- The [compatMode](https://developer.mozilla.org/en-US/docs/Web/API/Document/compatMode) property returns the rendering mode of the document, either `"CSS1Compat"` (standards mode) or `"BackCompat"` (quirks mode).
- The [contentType](https://developer.mozilla.org/en-US/docs/Web/API/Document/contentType) property returns the [media type](../web-http/Web-HTTP-Guides-MIME_types--58888ec1a1.md) of the document, such as `"text/html"` for HTML documents.

### DocumentType

A `DocumentType` in the document looks like this:

```xml
<!doctype name PUBLIC "publicId" "systemId">
```

There are three parts you can specify, which correspond to the three properties of the `DocumentType` node: [name](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/name), [publicId](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/publicId), and [systemId](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/systemId). For HTML documents, the doctype is always `<!doctype html>`, so the `name` is `"html"` and both `publicId` and `systemId` are empty strings.

### Element

An `Element` in the document looks like this:

```html
<p class="note" id="intro">This is a paragraph.</p>
```

In addition to the contents, there are two parts you can specify: the tag name and the attributes. The tag name corresponds to the [tagName](Web-API-Element-tagName--6262c95438.md) property of the `Element` node, which is `"P"` in this case (note that it is always in uppercase for HTML elements). The attributes correspond to the `Attr` nodes stored in the [attributes](https://developer.mozilla.org/en-US/docs/Web/API/Element/attributes) property of the `Element` node. We will discuss attributes in more detail in the [Element and its attributes](#element_and_its_attributes) section.

The `Element` node does not hold any data itself, so its `nodeValue` is always `null`. Its `textContent` is the concatenation of all its text node descendants in tree order, which is `"This is a paragraph."` in this case. For the following element:

```html
<div>Hello, <span>world</span>!</div>
```

The `textContent` is `"Hello, world!"`, concatenating the text node `"Hello, "`, the text node `"world"` inside the [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) element, and the text node `"!"`.

### CharacterData

[Text](Web-API-Text--2792566aeb.md), [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), and [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) all inherit from the [CharacterData](Web-API-CharacterData--b062658bac.md) interface, which is a subclass of `Node`. The `CharacterData` interface defines a single property, [data](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/data), which holds the text content of the node. The `data` property is also used to implement the `nodeValue` and `textContent` properties of these nodes.

For `Text` and `CDATASection`, the `data` property holds the text content of the node. In the following document (note that we use an SVG document, because HTML does not allow CDATA sections):

```svg
<text>Some text</text>
<style><![CDATA[h1 { color: red; }]]></style>
```

The text node inside the [text](../web-svg/Web-SVG-Reference-Element-text--d3ea856586.md) element has `"Some text"` as `data`, and the CDATA section inside the [style](../web-svg/Web-SVG-Reference-Element-style--eb96a12ac9.md) element has `"h1 { color: red; }"` as `data`.

For `Comment`, the `data` property holds the content of the comment, starting after the `<!--` and ending before the `-->`. For example, in the following document:

```html
<!-- This is a comment -->
```

The comment node has `" This is a comment "` as `data`.

For `ProcessingInstruction`, the `data` property holds the content of the processing instruction, starting after the target and ending before the `?>`. For example, in the following document:

```xml
<?xml-stylesheet type="text/xsl" href="style.xsl"?>
```

The processing instruction node has `'type="text/xsl" href="style.xsl"'` as `data`, and `"xml-stylesheet"` as its [target](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/target).

In addition, the `CharacterData` interface defines the [length](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/length) property, which returns the length of the `data` string, and the [substringData()](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/substringData) method, which returns a substring of the `data`.

### Attr

For the following element:

```html
<p class="note" id="intro">This is a paragraph.</p>
```

The `<p>` element has two attributes, represented by two `Attr` nodes. Each attribute consists of a name and a value, corresponding to the [name](https://developer.mozilla.org/en-US/docs/Web/API/Attr/name) and [value](https://developer.mozilla.org/en-US/docs/Web/API/Attr/value) properties. The first attribute has `"class"` as `name` and `"note"` as `value`, while the second attribute has `"id"` as `name` and `"intro"` as `value`.

## Element and its attributes

As previously mentioned, the attributes of an `Element` node are represented by `Attr` nodes, which are stored in a separate named node map, accessible via the [attributes](https://developer.mozilla.org/en-US/docs/Web/API/Element/attributes) property of the `Element` node. This [NamedNodeMap](Web-API-NamedNodeMap--5017339028.md) interface defines three important properties:

- [length](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/length), which returns the number of attributes.
- [item()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/item) method, which returns the `Attr` at a given index.
- [getNamedItem()](https://developer.mozilla.org/en-US/docs/Web/API/NamedNodeMap/getNamedItem) method, which returns the `Attr` with a given name.

The `Element` interface also defines several methods to work with attributes directly, without needing to access the named node map:

- [element.getAttribute(name)](Web-API-Element-getAttribute--fb77ab1e84.md) is equivalent to `element.attributes.getNamedItem(name).value`, if the attribute exists.
- [element.getAttributeNode(name)](Web-API-Element-getAttributeNode--0acca8810c.md) is equivalent to `element.attributes.getNamedItem(name)`.
- [element.hasAttribute(name)](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttribute) is equivalent to `element.attributes.getNamedItem(name) !== null`.
- [element.getAttributeNames()](Web-API-Element-getAttributeNames--0fa7b0e232.md) returns an array of all attribute names.
- [element.hasAttributes()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttributes) is equivalent to `element.attributes.length > 0`.

You can also access the owner element of an attribute via the [ownerElement](https://developer.mozilla.org/en-US/docs/Web/API/Attr/ownerElement) property of the `Attr` node.

There are two special attributes, `id` and `class`, which have their own properties on the `Element` interface: [id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id) and [className](Web-API-Element-className--599118da3e.md), that [reflect](Web-API-Document_Object_Model-Reflected_attributes--062df0b9a3.md) the value of the corresponding attribute. In addition, the [classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList) property returns a [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) representing the list of classes in the `class` attribute.

## Working with the element tree

Because `Element` nodes form the backbone of the document structure, you can specifically traverse the element nodes, skipping other nodes (such as `Text` and `Comment`).

- For all nodes, the [parentElement](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentElement) property returns the parent node if it is an `Element`, or `null` if the parent is not an `Element` (for example, if the parent is a `Document`). This is in contrast to [parentNode](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode), which returns the parent node regardless of its type.
- For `Document`, `DocumentFragment`, and `Element`, the [children](https://developer.mozilla.org/en-US/docs/Web/API/Element/children) property returns an [HTMLCollection](Web-API-HTMLCollection--b7c66c538d.md) of only the child `Element` nodes. This is in contrast to [childNodes](Web-API-Node-childNodes--569be46329.md), which returns all child nodes. The [firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/firstElementChild) and [lastElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/lastElementChild) properties return the first and last elements of this collection, respectively, or `null` if there are no child elements. The [childElementCount](https://developer.mozilla.org/en-US/docs/Web/API/Element/childElementCount) property returns the number of child elements.
- For `Element` and `CharacterData`, the [previousElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/previousElementSibling) and [nextElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/nextElementSibling) properties return the previous and next sibling node that is an `Element`, or `null` if there is no such sibling. This is in contrast to [previousSibling](Web-API-Node-previousSibling--988e996f85.md) and [nextSibling](Web-API-Node-nextSibling--8e6a68df24.md), which may return any type of sibling node.

## Comparing nodes

There are three important methods that compare nodes: [isEqualNode()](Web-API-Node-isEqualNode--7b37a67b16.md), [isSameNode()](https://developer.mozilla.org/en-US/docs/Web/API/Node/isSameNode), [compareDocumentPosition()](Web-API-Node-compareDocumentPosition--4be0084d97.md).

The `isSameNode()` method is legacy. Now, it behaves like the [strict equality operator](../web-javascript/Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md) (`===`), returning `true` if and only if the two nodes are the same object.

The `isEqualNode()` method compares two nodes structurally. Two nodes are considered equal if they have the same type, the same data, and their child nodes are also equal at each index. In the [Data of each node](#data_of_each_node) section, we already defined the data relevant for each node type:

- For `Document`, there is no data, so only the child nodes need to be compared.
- For `DocumentType`, the `name`, `publicId`, and `systemId` properties need to be compared.
- For `Element`, the `tagName` (more accurately, the `namespaceURI`, `prefix`, and `localName`; we will introduce these in the [XML namespaces](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/XML_namespaces) guide) and the attributes need to be compared.
- For `Attr`, the `name` (more accurately, the `namespaceURI`, `prefix`, and `localName`; we will introduce these in the [XML namespaces](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model/XML_namespaces) guide) and `value` properties need to be compared.
- For all `CharacterData` nodes (`Text`, `CDATASection`, `Comment`, and `ProcessingInstruction`), the `data` property needs to be compared. For `ProcessingInstruction`, the `target` property also needs to be compared.

The `a.compareDocumentPosition(b)` method compares two nodes by tree order. It returns a bitmask indicating their relative positions. The possible cases are:

- Returns `0` if `a` and `b` are the same node.
- If the two nodes are both attributes of the same element node, returns `Node.DOCUMENT_POSITION_PRECEDING | Node.DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC` (34) if `a` precedes `b` in the attribute list, or `Node.DOCUMENT_POSITION_FOLLOWING | Node.DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC` (36) if `a` follows `b`. If either node is an attribute, the owner element is used for further comparisons.
- If the two nodes don't have the same root node, returns either `Node.DOCUMENT_POSITION_DISCONNECTED | Node.DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC | Node.DOCUMENT_POSITION_PRECEDING` (35) or `Node.DOCUMENT_POSITION_DISCONNECTED | Node.DOCUMENT_POSITION_IMPLEMENTATION_SPECIFIC | Node.DOCUMENT_POSITION_FOLLOWING` (37). Which one is returned is implementation-specific.
- If `a` is an ancestor of `b` (including when `b` is an attribute of `a`), returns `Node.DOCUMENT_POSITION_CONTAINS | Node.DOCUMENT_POSITION_PRECEDING` (10).
- If `a` is a descendant of `b` (including when `a` is an attribute of `b`), returns `Node.DOCUMENT_POSITION_CONTAINED_BY | Node.DOCUMENT_POSITION_FOLLOWING` (20).
- If `a` precedes `b` in tree order, returns `Node.DOCUMENT_POSITION_PRECEDING` (2).
- If `a` follows `b` in tree order, returns `Node.DOCUMENT_POSITION_FOLLOWING` (4).

Bitmask values are used, so you can use a bitwise AND operation to check for specific relationships. For example, to check if `a` precedes `b`, you can do:

```js
if (a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_PRECEDING) {
  // a precedes b
}
```

Which accounts for the cases of `a` and `b` being attributes of the same element, `a` being an ancestor of `b`, and `a` preceding `b` in tree order.

## Summary

Here are all the features we've introduced so far. There are a lot, but they are all useful in different scenarios.

- All nodes in the DOM implement the [Node](Web-API-Node--b814dc1657.md) interface.
- To navigate around the DOM tree: [parentNode](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode), [childNodes](Web-API-Node-childNodes--569be46329.md), [firstChild](Web-API-Node-firstChild--937c463083.md)/[lastChild](https://developer.mozilla.org/en-US/docs/Web/API/Node/lastChild), [hasChildNodes()](https://developer.mozilla.org/en-US/docs/Web/API/Node/hasChildNodes), [getRootNode()](Web-API-Node-getRootNode--5ba841a814.md), [previousSibling](Web-API-Node-previousSibling--988e996f85.md)/[nextSibling](Web-API-Node-nextSibling--8e6a68df24.md).
- To navigate around the element tree: [parentElement](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentElement), [children](https://developer.mozilla.org/en-US/docs/Web/API/Element/children), [firstElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/firstElementChild)/[lastElementChild](https://developer.mozilla.org/en-US/docs/Web/API/Element/lastElementChild), [childElementCount](https://developer.mozilla.org/en-US/docs/Web/API/Element/childElementCount), [previousElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/previousElementSibling)/[nextElementSibling](https://developer.mozilla.org/en-US/docs/Web/API/Element/nextElementSibling).
- The [nodeType](Web-API-Node-nodeType--84db99d461.md) property indicates the type of the node. The [nodeName](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeName), [nodeValue](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeValue), and [textContent](Web-API-Node-textContent--bc984df7ef.md) properties provide the data held by the node.
- The [Document](Web-API-Document--50ea3a2869.md) node and its two important children: [doctype](https://developer.mozilla.org/en-US/docs/Web/API/Document/doctype) and [documentElement](https://developer.mozilla.org/en-US/docs/Web/API/Document/documentElement).
- The [DocumentType](Web-API-DocumentType--ba83bc53a0.md) node and its three properties: [name](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/name), [publicId](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/publicId), and [systemId](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/systemId).
- The [Element](Web-API-Element--269bf6482f.md) node and its properties: [tagName](Web-API-Element-tagName--6262c95438.md), [attributes](https://developer.mozilla.org/en-US/docs/Web/API/Element/attributes).
- The [Attr](Web-API-Attr--cccf5b5864.md) node and its properties: [name](https://developer.mozilla.org/en-US/docs/Web/API/Attr/name) and [value](https://developer.mozilla.org/en-US/docs/Web/API/Attr/value).
- The [CharacterData](Web-API-CharacterData--b062658bac.md) interface and its property: [data](https://developer.mozilla.org/en-US/docs/Web/API/CharacterData/data).
- The four [CharacterData](Web-API-CharacterData--b062658bac.md) subclasses: [Text](Web-API-Text--2792566aeb.md), [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), and [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md). `ProcessingInstruction` also has the [target](https://developer.mozilla.org/en-US/docs/Web/API/ProcessingInstruction/target) property.
- The various ways to work with attributes, including the [id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id), [className](Web-API-Element-className--599118da3e.md), and [classList](https://developer.mozilla.org/en-US/docs/Web/API/Element/classList) properties.
- The three methods to compare nodes: [isEqualNode()](Web-API-Node-isEqualNode--7b37a67b16.md), [isSameNode()](https://developer.mozilla.org/en-US/docs/Web/API/Node/isSameNode), and [compareDocumentPosition()](Web-API-Node-compareDocumentPosition--4be0084d97.md).
