---
title: 'MDN — Document: createAttributeNS() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttributeNS
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2c0dae3da45d0bed715ffdd22c15440a301a8bb3f5118eb43ef5bc4d49c4fdca
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 438
---

# MDN — Document: createAttributeNS() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Attr: localName property](Web-API-Attr-localName--6fdd4bb29d.md) · [Attr: namespaceURI property](Web-API-Attr-namespaceURI--b3990c0dba.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: createElementNS() method](Web-API-Document-createElementNS--231977e422.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttributeNS) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createattributens/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/createattributens/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.createAttributeNS`

## Reference text

The **`createAttributeNS()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface creates a new attribute node with the specified namespace URI and qualified name.

The object created is a node implementing the [Attr](Web-API-Attr--cccf5b5864.md) interface.
The DOM does not enforce what sort of attributes can be added to a particular element in this manner.

## Syntax

```js-nolint
createAttributeNS(namespaceURI, qualifiedName)
```

### Parameters

- `namespaceURI`
  - : A string that specifies the [namespaceURI](Web-API-Attr-namespaceURI--b3990c0dba.md) to associate with the attribute, or the empty string.
    In HTML documents, most attributes are in the **null namespace** — use the empty string for these.
    Use a specific namespace URI only when creating a namespaced attribute, such as `xml:lang` or `xml:space`.
    Some namespace URIs are:
    - XML: `http://www.w3.org/XML/1998/namespace` (for `xml:lang`, `xml:space`)
    - XMLNS: `http://www.w3.org/2000/xmlns/` (for `xmlns`, `xmlns:*`)
    - XLink: `http://www.w3.org/1999/xlink` (for `xlink:href`, `xlink:title`, etc.)
- `qualifiedName`
  - : A string containing the qualified name of the new attribute.
    The [name](https://developer.mozilla.org/en-US/docs/Web/API/Attr/name) property of the created attribute is initialized with this value.

    The format of the qualified name is `prefix:localName` or `localName`, where the parts are defined as:
    - `prefix` *[optional]*
      - : A "short alias" for the namespace.
        The prefix is optional, but if it is specified the `namespaceURI` parameter must also be specified.
        If the prefix is set to `xml` or `xmlns`, the `namespaceURI` must be set to `http://www.w3.org/XML/1998/namespace` or `http://www.w3.org/2000/xmlns/`, respectively.

        The value is used to initialize the new attribute's [prefix](https://developer.mozilla.org/en-US/docs/Web/API/Attr/prefix) property.
        Defaults to `null`.

    - `localName`
      - : The local name of the attribute.
        The value is used to initialize the new attribute's [localName](Web-API-Attr-localName--6fdd4bb29d.md) property.

### Return value

The new [Attr](Web-API-Attr--cccf5b5864.md) node.

### Exceptions

- `NamespaceError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [`namespaceURI`](#namespaceuri) value is:
    - not a valid namespace URI.
    - set to the empty string when `prefix` has a value.
    - not the value `http://www.w3.org/XML/1998/namespace` or `http://www.w3.org/2000/xmlns/` when [`prefix`](#prefix) is set to `xml` or `xmlns`, respectively.
- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either the `prefix` or `localName` is not valid:
    - The `prefix` must have at least one character, and cannot contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively).
    - The `localName` must have at least one character, and may not contain ASCII whitespace, `NULL`, `/`, `=` or `>` (U+0000, U+002F, U+003D, or U+003E, respectively).

    > [!NOTE]
    > Earlier versions of the specification were more restrictive, requiring that the `localName` be a valid [XML name](https://www.w3.org/TR/xml/#dt-name).

## Examples

### Creating a namespaced attribute

This example creates an `xml:lang` attribute with the XML namespace and attaches it to a paragraph element.
This attribute specifies the language of the element's content for XML processing.

```html
<p id="greeting">Bonjour!</p>
```

```js
const el = document.getElementById("greeting");
const attr = document.createAttributeNS(
  "http://www.w3.org/XML/1998/namespace",
  "xml:lang",
);
attr.value = "fr";
el.setAttributeNode(attr);
```

### Creating an unprefixed attribute

In HTML documents, unprefixed attributes (such as SVG presentation attributes like `viewBox`) are in the null namespace.
Use the empty string for the `namespaceURI` parameter to match this.

```html
<svg id="svg"></svg>
```

```js
const svg = document.getElementById("svg");
const attr = document.createAttributeNS("", "viewBox");
attr.value = "0 0 100 100";
svg.setAttributeNode(attr);
console.log(svg.getAttribute("viewBox")); // "0 0 100 100"
```

Note that, in most cases, you can use [Element.setAttribute()](Web-API-Element-setAttribute--94bc409c95.md) instead of `createAttributeNS()` for unprefixed attributes:

```js
svg.setAttribute("viewBox", "0 0 100 100");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttributeNS)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttributeNS)

## See also

- [Document.createAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Document/createAttribute)
- [Document.createElementNS()](Web-API-Document-createElementNS--231977e422.md)
- [Element.setAttributeNS()](Web-API-Element-setAttributeNS--e37f453f4a.md)
- [Element.setAttributeNode()](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNode)
- [Element.setAttributeNodeNS()](Web-API-Element-setAttributeNodeNS--447d531156.md)
