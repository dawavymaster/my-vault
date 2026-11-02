---
title: 'MDN — Element: getAttributeNodeNS() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNodeNS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 63674182e133c4ca4d6997ab72e313a356ead9aeaedcc96f943665e4210232fa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — Element: getAttributeNodeNS() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Document: createAttributeNS() method](Web-API-Document-createAttributeNS--500329e515.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttributeNS() method](Web-API-Element-getAttributeNS--a7e44bd6f7.md) · [Element: getAttributeNode() method](Web-API-Element-getAttributeNode--0acca8810c.md) · [Element: setAttributeNodeNS() method](Web-API-Element-setAttributeNodeNS--447d531156.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNodeNS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattributenodens/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/getattributenodens/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.getAttributeNodeNS`

## Reference text

The **`getAttributeNodeNS()`** method of the [Element](Web-API-Element--269bf6482f.md) interface returns the specified namespaced attribute of the specified element, as an [Attr](Web-API-Attr--cccf5b5864.md) node. It returns `null` if the element doesn't have an attribute with the given name in the namespace.

This method is useful if you need the namespaced attribute's [instance properties](Web-API-Attr--cccf5b5864.md).
If you only need the namespaced attribute's value, you can use the [getAttributeNS()](Web-API-Element-getAttributeNS--a7e44bd6f7.md) method instead.

If you are working with HTML documents and you don't need to specify the requested attribute as being part of a specific namespace, use the [getAttributeNode()](Web-API-Element-getAttributeNode--0acca8810c.md) method instead.

## Syntax

```js-nolint
getAttributeNodeNS(namespace, localName)
```

### Parameters

- `namespace`
  - : A string specifying the namespace of the attribute, or `null` for no explicit namespace.
- `localName`
  - : A string specifying the name of the attribute.

### Return value

An `Attr` node for the attribute, or `null` if the element doesn't have an attribute with the given name in the namespace.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNodeNS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/getAttributeNodeNS)

## See also

- [Document.createAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttribute)
- [Document.createAttributeNS()](Web-API-Document-createAttributeNS--500329e515.md)
- [Element.setAttributeNodeNS()](Web-API-Element-setAttributeNodeNS--447d531156.md)
