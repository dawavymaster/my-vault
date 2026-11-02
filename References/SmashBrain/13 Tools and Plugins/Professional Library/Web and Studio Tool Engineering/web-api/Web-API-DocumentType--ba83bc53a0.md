---
title: MDN — DocumentType
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DocumentType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 78c0bc55a5f98c782c00266688b4b3889d2c2e357e23cd407ecdc51ad23c7723
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — DocumentType

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document Object Model (DOM)](Web-API-Document_Object_Model--aeb1a18583.md) · [Node](Web-API-Node--b814dc1657.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documenttype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/documenttype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DocumentType`

## Reference text

The **`DocumentType`** interface represents a [Node](Web-API-Node--b814dc1657.md) containing a doctype.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType)

## Instance properties

_Inherits properties from its parent, [Node](Web-API-Node--b814dc1657.md)._

- [DocumentType.name](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/name) *[read-only]*
  - : The type of the document. It is always `"html"` for HTML documents, but will vary for XML documents.
- [DocumentType.publicId](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/publicId) *[read-only]*
  - : A string with an identifier of the type of document. Empty if the doctype given specifies no public ID.
- [DocumentType.systemId](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/systemId) *[read-only]*
  - : A string containing the URL to the associated DTD. Empty if the doctype given specifies no system ID.

## Instance methods

_Inherits methods from its parent, [Node](Web-API-Node--b814dc1657.md)._

- [DocumentType.after()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/after)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings in the children list of the
    object's parent, just after this node.
- [DocumentType.before()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/before)
  - : Inserts a set of [Node](Web-API-Node--b814dc1657.md) objects or strings in the children list of the
    object's parent, just before this node.
- [DocumentType.remove()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/remove)
  - : Removes this object from its parent children list.
- [DocumentType.replaceWith()](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType/replaceWith)
  - : Replaces the document type with a set of given nodes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DocumentType)

## See also

- [The DOM interfaces index.](Web-API-Document_Object_Model--aeb1a18583.md)
- [DOMImplementation.createDocumentType()](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createDocumentType) to create a new `DocumentType` node.
