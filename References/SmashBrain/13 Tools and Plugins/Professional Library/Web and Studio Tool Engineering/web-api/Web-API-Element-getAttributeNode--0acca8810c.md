---
title: 'MDN — Element: getAttributeNode() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48285c98e79166c5f26661277fce0c05967215020cc9829c8adddec24059d422
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — Element: getAttributeNode() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [Node: nextSibling property](Web-API-Node-nextSibling--8e6a68df24.md) · [Node: previousSibling property](Web-API-Node-previousSibling--988e996f85.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattributenode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattributenode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getAttributeNode`

## Reference text

The **`getAttributeNode()`** method of the [Element](Web-API-Element--269bf6482f.md) interface returns the specified attribute of the specified element, as an [Attr](Web-API-Attr--cccf5b5864.md) node. It returns `null` if the element doesn't have an attribute with the given name.

This method is useful if you need the attribute's [instance properties](Web-API-Attr--cccf5b5864.md).
If you only need the attribute's value, you can use the [getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md) method instead.

## Syntax

```js-nolint
getAttributeNode(attrName)
```

### Parameters

- `attrName`
  - : A string specifying the name of the attribute. When called on an HTML element in a DOM flagged as an HTML document, the name is normalized to lowercase.

### Return value

An `Attr` node for the attribute, or `null` if the element doesn't have an attribute with the given name.

> [!NOTE]
> The `Attr` node inherits from `Node`, but is not considered a part of the document tree. Common `Node` attributes like [`parentNode`](https://developer.mozilla.org/en-US/docs/Web/API/Node/parentNode), [`previousSibling`](Web-API-Node-previousSibling--988e996f85.md), and [`nextSibling`](Web-API-Node-nextSibling--8e6a68df24.md) are `null` for an `Attr` node. You can, however, get the element to which the attribute belongs with the [ownerElement](https://developer.mozilla.org/en-US/docs/Web/API/Attr/ownerElement) property.

## Examples

```js
// html: <div id="top" />
const t = document.getElementById("top");
const idAttr = t.getAttributeNode("id");
console.log(idAttr.value); // "top"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNode)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNode)

## See also

- [Document.createAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttribute)
- [Element.setAttributeNode()](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNode)
- [Element.removeAttributeNode()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttributeNode)
