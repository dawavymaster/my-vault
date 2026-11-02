---
title: 'MDN — Document: createTreeWalker() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/createTreeWalker
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 108e8fa9014dc31174e717242ee7650f4bb53d5f618371129d2c027116c3db9b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 376
---

# MDN — Document: createTreeWalker() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md) · [Element](Web-API-Element--269bf6482f.md) · [Node](Web-API-Node--b814dc1657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTreeWalker) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createtreewalker/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createtreewalker/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.createTreeWalker`

## Reference text

The **`Document.createTreeWalker()`** creator method returns a newly created [TreeWalker](Web-API-TreeWalker--efdab2ee5f.md) object.

## Syntax

```js-nolint
createTreeWalker(root)
createTreeWalker(root, whatToShow)
createTreeWalker(root, whatToShow, filter)
```

### Parameters

- `root`
  - : A [Node](Web-API-Node--b814dc1657.md) representing the root of the `TreeWalker` object, which is the initial value of [TreeWalker.currentNode](https://developer.mozilla.org/en-US/docs/Web/API/TreeWalker/currentNode).

- `whatToShow` *[optional]*
  - : An `unsigned long` representing a bitmask created by combining the constant properties of [`NodeFilter`](https://dom.spec.whatwg.org/#interface-nodefilter). It is a convenient way of filtering for certain types of node. It defaults to `0xFFFFFFFF`, representing the `NodeFilter.SHOW_ALL` constant.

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
  - : A callback function or an object with an `acceptNode()` method, which returns `NodeFilter.FILTER_ACCEPT`, `NodeFilter.FILTER_REJECT`, or `NodeFilter.FILTER_SKIP`. The function or method will be called for each node in the subtree based at `root` which is accepted as included by the `whatToShow` flag to determine whether or not to include it in the list of iterable nodes:
    - If the return value is `NodeFilter.FILTER_ACCEPT`, this node is included.
    - If the return value is `NodeFilter.FILTER_REJECT`, any node in the subtree based at this node is not included.
    - If the return value is `NodeFilter.FILTER_SKIP`, this node is not included.

### Return value

A new [TreeWalker](Web-API-TreeWalker--efdab2ee5f.md) object.

## Examples

### Using whatToShow

This example uses `whatToShow` to transform text contents into upper case. Note that the text nodes of the descendants of the `#root` element are also traversed despite the fact that they are not child nodes of the `#root` element.

#### HTML

```html
<div id="root">
  This is a text node.
  <span>And this is a <code>span</code> element.</span>
</div>
```

#### CSS

```css
span {
  background-color: aqua;
}
```

#### JavaScript

```js
const treeWalker = document.createTreeWalker(
  document.querySelector("#root"),
  NodeFilter.SHOW_TEXT,
);

while (treeWalker.nextNode()) {
  const node = treeWalker.currentNode;
  node.data = node.data.toUpperCase();
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTreeWalker)

### Using filter

This example uses `filter` to escape text contents. For any text node, its content will be escaped using [encodeURI()](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md) if it is a descendant of an `.escape` element but not of any `.no-escape` element.

#### HTML

```html
<div>
  <div>
    This is not escaped. <span class="escape">But this is escaped.</span>
  </div>
  <div class="escape">This is escaped.</div>
  <div class="no-escape">This is not escaped.</div>
</div>
<hr />
<div class="escape">
  <div>
    This is escaped. <span class="no-escape">But this is not escaped.</span>
  </div>
  <div class="no-escape">This is not escaped.</div>
</div>
<hr />
<div class="no-escape">
  <div>This is not escaped.</div>
  <div class="escape">This is not escaped.</div>
</div>
```

#### CSS

```css hidden
div {
  margin: 0.25em 0;
  padding: 0.25em;
}
span {
  display: inline-block;
}
```

```css
.escape {
  border: dashed;
}
.no-escape {
  border: solid;
}
```

#### JavaScript

```js
const treeWalker = document.createTreeWalker(
  document.body,
  NodeFilter.SHOW_ELEMENT,
  (node) =>
    node.classList.contains("no-escape")
      ? NodeFilter.FILTER_REJECT
      : node.closest(".escape")
        ? NodeFilter.FILTER_ACCEPT
        : NodeFilter.FILTER_SKIP,
);

while (treeWalker.nextNode()) {
  for (const node of treeWalker.currentNode.childNodes) {
    if (node.nodeType === Node.TEXT_NODE && /\S/.test(node.data)) {
      // Exclude whitespace-only text nodes
      node.data = encodeURI(node.data.replace(/\s+/g, " "));
    }
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTreeWalker)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTreeWalker)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createTreeWalker)

## See also

- [TreeWalker](Web-API-TreeWalker--efdab2ee5f.md): Related interface
