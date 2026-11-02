---
title: MDN — Axes
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Reference/Axes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e31773384dd4a85cb1714db7fd964c0f07a0cfec5e5aa40ffc403c92d666113b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 398
---

# MDN — Axes

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XPath](Web-XML-XPath--ac7adad541.md) · [Transforming XML with XSLT](Web-XML-XSLT-Guides-Transforming_XML_with_XSLT--3f40a9dde8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Reference/Axes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/reference/axes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/reference/axes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

There are thirteen different axes in the [XPath](Web-XML-XPath--ac7adad541.md) specification. An axis represents a relationship to the context node, and is used to locate nodes relative to that node on the tree.

For further information on using XPath expressions, please see the [Transforming XML with XSLT](Web-XML-XSLT-Guides-Transforming_XML_with_XSLT--3f40a9dde8.md) guide. Also see the ['axes' section in the xpath spec](https://www.w3.org/TR/xpath-3/#axes).

- `ancestor`
  - : Indicates all the ancestors of the context node beginning with the parent node and traveling through to the root node.
- `ancestor-or-self`
  - : Indicates the context node and all of its ancestors, including the root node.
- `attribute`
  - : Indicates the attributes of the context node. Only elements have attributes. This axis can be abbreviated with the at sign (`@`).
- `child`
  - : Indicates the children of the context node. If an XPath expression does not specify an axis, this is understood by default. Since only the root node or element nodes have children, any other use will select nothing.
- `descendant`
  - : Indicates all the children of the context node, and all of their children, and so forth. Attribute and namespace nodes are **not** included - the `parent` of an `attribute` node is an element node, but `attribute` nodes are not the children of their parents.
- `descendant-or-self`
  - : Indicates the context node and all of its descendants. Attribute and namespace nodes are **not** included - the `parent` of an `attribute` node is an element node, but `attribute` nodes are not the children of their parents.
- `following`
  - : Indicates all the nodes that appear after the context node, except any `descendant`, `attribute`, and `namespace` nodes.
- `following-sibling`
  - : Indicates all the nodes that have the same parent as the context node and appear after the context node in the source document.
- `namespace` _(not supported)_
  - : Indicates all the nodes that are in scope for the context node. In this case, the context node must be an element node.
- `parent`
  - : Indicates the single node that is the parent of the context node. It can be abbreviated as two periods (`..`).
- `preceding`
  - : Indicates all the nodes that precede the context node in the document except any `ancestor`, `attribute` and `namespace` nodes.
- `preceding-sibling`
  - : Indicates all the nodes that have the same parent as the context node and appear before the context node in the source document.
- `self`
  - : Indicates the context node itself. It can be abbreviated as a single period (`.`).
