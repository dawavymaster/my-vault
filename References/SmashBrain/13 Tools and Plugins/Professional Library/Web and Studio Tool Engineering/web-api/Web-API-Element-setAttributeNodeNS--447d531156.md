---
title: 'MDN — Element: setAttributeNodeNS() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNodeNS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa7c32ec7f77c8a3a6e6b9629924e7c8c7bffa7c953ea2ff4be15f4f709bd42f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — Element: setAttributeNodeNS() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Document: createAttributeNS() method](Web-API-Document-createAttributeNS--500329e515.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttributeNodeNS() method](Web-API-Element-getAttributeNodeNS--dd178cac50.md) · [Element: setAttribute() method](Web-API-Element-setAttribute--94bc409c95.md) · [Element: setAttributeNS() method](Web-API-Element-setAttributeNS--e37f453f4a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNodeNS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/setattributenodens/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/setattributenodens/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.setAttributeNodeNS`

## Reference text

The **`setAttributeNodeNS()`** method of the [Element](Web-API-Element--269bf6482f.md) interface adds a new namespaced [Attr](Web-API-Attr--cccf5b5864.md) node to an element.

If you don't need to work with the attribute node (such as cloning from another element) before adding it, you can use the [setAttributeNS()](Web-API-Element-setAttributeNS--e37f453f4a.md) method instead.

If you are working with HTML documents and you don't need to specify the requested attribute as being part of a specific namespace, use the [setAttribute()](Web-API-Element-setAttribute--94bc409c95.md) method instead.

## Syntax

```js-nolint
setAttributeNodeNS(attributeNode)
```

### Parameters

- `attributeNode`
  - : The [Attr](Web-API-Attr--cccf5b5864.md) node to add to the element.

### Return value

The replaced attribute node, if any, returned by this function.

## Examples

```js
// <div id="one" xmlns:myNS="http://www.mozilla.org/ns/specialspace"
//            myNS:special-align="utterleft">one</div>
// <div id="two">two</div>

const myns = "http://www.mozilla.org/ns/specialspace";
const d1 = document.getElementById("one");
const d2 = document.getElementById("two");
const a = d1.getAttributeNodeNS(myns, "special-align");
d2.setAttributeNodeNS(a.cloneNode(true));
alert(d2.attributes[1].value); // returns: `utterleft'
```

## Notes

If the specified attribute already exists on the element, then that attribute is replaced with the new one and the replaced one is returned.

Note that if you try to set without cloning the node, you may see `NS_ERROR_DOM_INUSE_ATTRIBUTE_ERR` "Attribute already in use" error, as the DOM requires cloning for [Attr](Web-API-Attr--cccf5b5864.md) to be reused (unlike other Nodes which can be moved).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNodeNS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNodeNS)

## See also

- [Document.createAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttribute)
- [Document.createAttributeNS()](Web-API-Document-createAttributeNS--500329e515.md)
- [Element.getAttributeNodeNS()](Web-API-Element-getAttributeNodeNS--dd178cac50.md)
