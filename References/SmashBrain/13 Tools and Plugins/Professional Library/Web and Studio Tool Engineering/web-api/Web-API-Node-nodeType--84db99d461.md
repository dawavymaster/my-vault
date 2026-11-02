---
title: 'MDN — Node: nodeType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 69867ba83394754f4f8b46dbf4f909edbfa50edbca88b662c6546e7176db26f9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
---

# MDN — Node: nodeType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Element](Web-API-Element--269bf6482f.md) · [Node](Web-API-Node--b814dc1657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/nodetype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/node/nodetype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Node.nodeType`

## Reference text

The read-only **`nodeType`** property of a [Node](Web-API-Node--b814dc1657.md) interface is an integer
that identifies what the node is. It distinguishes different kinds of nodes from each other,
such as [elements](Web-API-Element--269bf6482f.md), [text](Web-API-Text--2792566aeb.md), and [comments](https://developer.mozilla.org/en-US/docs/Web/API/Comment).

## Value

An integer which specifies the type of the node. Possible values are:

- `Node.ELEMENT_NODE` (`1`)
  - : An [Element](Web-API-Element--269bf6482f.md) node like [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) or [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md).
- `Node.ATTRIBUTE_NODE` (`2`)
  - : An [Attribute](Web-API-Attr--cccf5b5864.md) of an [Element](Web-API-Element--269bf6482f.md).
- `Node.TEXT_NODE` (`3`)
  - : The actual [Text](Web-API-Text--2792566aeb.md) inside an [Element](Web-API-Element--269bf6482f.md) or [Attr](Web-API-Attr--cccf5b5864.md).
- `Node.CDATA_SECTION_NODE` (`4`)
  - : A [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), such as `<!CDATA[[ … ]]>`
- `Node.PROCESSING_INSTRUCTION_NODE` (`7`)
  - : A [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md) of an XML document, such as `<?xml-stylesheet … ?>`.
- `Node.COMMENT_NODE` (`8`)
  - : A [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment) node, such as `<!-- … -->`.
- `Node.DOCUMENT_NODE` (`9`)
  - : A [Document](Web-API-Document--50ea3a2869.md) node.
- `Node.DOCUMENT_TYPE_NODE` (`10`)
  - : A [DocumentType](Web-API-DocumentType--ba83bc53a0.md) node, such as `<!doctype html>`.
- `Node.DOCUMENT_FRAGMENT_NODE` (`11`)
  - : A [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) node.

The following constants have been deprecated and are not in use anymore: `Node.ENTITY_REFERENCE_NODE` (`5`),
`Node.ENTITY_NODE` (`6`), and `Node.NOTATION_NODE` (`12`).

## Examples

### Different types of nodes

```js
document.nodeType === Node.DOCUMENT_NODE; // true
document.doctype.nodeType === Node.DOCUMENT_TYPE_NODE; // true

document.createDocumentFragment().nodeType === Node.DOCUMENT_FRAGMENT_NODE; // true

const p = document.createElement("p");
p.textContent = "Once upon a time…";

p.nodeType === Node.ELEMENT_NODE; // true
p.firstChild.nodeType === Node.TEXT_NODE; // true
```

### Comments

This example checks if the first node inside the document element is a comment, and
displays a message if not.

```js
const node = document.documentElement.firstChild;
if (node.nodeType !== Node.COMMENT_NODE) {
  console.warn("You should comment your code!");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Node/nodeType)
