---
title: MDN — Attr
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Attr
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f6e1f076a68d4e02bc449d3b26cefa2ed80416ca2b29b143228ebdc0631729b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 364
---

# MDN — Attr

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attribute](../glossary/Glossary-Attribute--2c768efc91.md) · [Attr: localName property](Web-API-Attr-localName--6fdd4bb29d.md) · [Attr: namespaceURI property](Web-API-Attr-namespaceURI--b3990c0dba.md) · [CharacterData](Web-API-CharacterData--b062658bac.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element](Web-API-Element--269bf6482f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Attr) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/attr/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/attr/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.Attr`

## Reference text

The **`Attr`** interface represents one of an element's attributes as an object. In most situations, you will directly retrieve the attribute value as a string (e.g., [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md)), but some cases may require interacting with `Attr` instances (e.g., [Element.getAttributeNode()](Web-API-Element-getAttributeNode--0acca8810c.md)).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr)

The core idea of an object of type `Attr` is the association between a _name_ and a _value_. An attribute may also be part of a _namespace_ and, in this case, it also has a URI identifying the namespace, and a prefix that is an abbreviation for the namespace.

The name is deemed _local_ when it ignores the eventual namespace prefix and deemed _qualified_ when it includes the prefix of the namespace, if any, separated from the local name by a colon (`:`). We have three cases: an attribute outside of a namespace, an attribute inside a namespace without a prefix defined, an attribute inside a namespace with a prefix:

| Attribute | Namespace name | Namespace prefix | Attribute local name | Attribute qualified name |
| --------- | -------------- | ---------------- | -------------------- | ------------------------ |
| `myAttr`  | _none_         | _none_           | `myAttr`             | `myAttr`                 |
| `myAttr`  | `mynamespace`  | _none_           | `myAttr`             | `myAttr`                 |
| `myAttr`  | `mynamespace`  | `myns`           | `myAttr`             | `myns:myAttr`            |

> [!NOTE]
> This interface represents only attributes present in the tree representation of an SVG, HTML, or MathML [Element](Web-API-Element--269bf6482f.md). It doesn't represent the properties of the interface associated with that element, such as the properties of [HTMLTableElement](Web-API-HTMLTableElement--244033ef7a.md) for a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element. (See [this article](../glossary/Glossary-Attribute--2c768efc91.md) for more information about attributes and how they are _reflected_ into properties.)

## Instance properties

_This interface also inherits the properties of its parent interfaces, [Node](Web-API-Node--b814dc1657.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

- [localName](Web-API-Attr-localName--6fdd4bb29d.md) *[read-only]*
  - : A string representing the local part of the qualified name of the attribute.
- [name](https://developer.mozilla.org/en-US/docs/Web/API/Attr/name) *[read-only]*
  - : The attribute's _qualified name_. If the attribute is not in a namespace, it will be the same as [localName](Web-API-Attr-localName--6fdd4bb29d.md) property.
- [namespaceURI](Web-API-Attr-namespaceURI--b3990c0dba.md) *[read-only]*
  - : A string representing the URI of the namespace of the attribute, or `null` if there is no namespace.
- [ownerElement](https://developer.mozilla.org/en-US/docs/Web/API/Attr/ownerElement) *[read-only]*
  - : The [Element](Web-API-Element--269bf6482f.md) the attribute belongs to.
- [prefix](https://developer.mozilla.org/en-US/docs/Web/API/Attr/prefix) *[read-only]*
  - : A string representing the namespace prefix of the attribute, or `null` if a namespace without prefix or no namespace are specified.
- [specified](https://developer.mozilla.org/en-US/docs/Web/API/Attr/specified) *[read-only]* *[deprecated]*
  - : This property always returns `true`.
- [value](https://developer.mozilla.org/en-US/docs/Web/API/Attr/value)
  - : The attribute's value, a string that can be set and get using this property.

## Instance methods

_This interface has no specific methods, but inherits the methods of its parent interfaces, [Node](Web-API-Node--b814dc1657.md) and [EventTarget](Web-API-EventTarget--2559768534.md)._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Attr)

## See also

- Other nodes are [CDATASection](https://developer.mozilla.org/en-US/docs/Web/API/CDATASection), [CharacterData](Web-API-CharacterData--b062658bac.md), [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment), [Document](Web-API-Document--50ea3a2869.md), [Element](Web-API-Element--269bf6482f.md), [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md), and [Text](Web-API-Text--2792566aeb.md).
