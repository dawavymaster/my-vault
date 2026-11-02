---
title: 'MDN — XMLSerializer: serializeToString() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer/serializeToString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9705519981fb72b7ec84f9729000c556b53b89ef68dacead066a02124ad733ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 284
---

# MDN — XMLSerializer: serializeToString() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [DOMParser](Web-API-DOMParser--0f73b0f75a.md) · [Document](Web-API-Document--50ea3a2869.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [DocumentType](Web-API-DocumentType--ba83bc53a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer/serializeToString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlserializer/serializetostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlserializer/serializetostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.XMLSerializer.serializeToString`

## Reference text

The [XMLSerializer](Web-API-XMLSerializer--bed5291999.md) method
**`serializeToString()`** constructs a string representing the
specified [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) tree in [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) form.

## Syntax

```js-nolint
serializeToString(rootNode)
```

### Parameters

- `rootNode`
  - : The [Node](Web-API-Node--b814dc1657.md) to use as the root of the DOM tree or subtree for which to
    construct an XML representation.

### Return value

A string containing the XML representation of the specified DOM tree.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the specified `rootNode` is not a compatible node type. The root node
    must be either [Node](Web-API-Node--b814dc1657.md) or [Attr](Web-API-Attr--cccf5b5864.md).
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the tree could not be successfully serialized, probably due to issues with the
    content's compatibility with XML serialization.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if a serialization of HTML was requested but could not succeed due to the content not
    being well-formed.

## Usage notes

### Compatible node types

The specified root node—and all of its descendants—must be compatible with the XML
serialization algorithm. The root node itself must be either a [Node](Web-API-Node--b814dc1657.md) or
[Attr](Web-API-Attr--cccf5b5864.md) object.

The following types are also permitted as descendants of the root node, in addition to
`Node` and `Attr`:

- [DocumentType](Web-API-DocumentType--ba83bc53a0.md)
- [Document](Web-API-Document--50ea3a2869.md)
- [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md)
- [Element](Web-API-Element--269bf6482f.md)
- [Comment](https://developer.mozilla.org/en-US/docs/Web/API/Comment)
- [Text](Web-API-Text--2792566aeb.md)
- [ProcessingInstruction](Web-API-ProcessingInstruction--5c322b2c57.md)
- [Attr](Web-API-Attr--cccf5b5864.md)

If any other type is encountered, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) exception is thrown.

### Notes on the resulting XML

There are some things worth noting about the XML output by
`serializeToString()`:

- For XML serializations, `Element` and `Attr` nodes are always
  serialized with their [namespaceURI](Web-API-Element-namespaceURI--f5974ad9cb.md) intact. This
  may mean that a previously-specified [prefix](https://developer.mozilla.org/en-US/docs/Web/API/Element/prefix) or default
  namespace may be dropped or altered.
- The resulting XML is compatible with the HTML parser.
- Elements in the HTML namespace that have no child nodes (thereby representing empty
  tags) are serialized with both begin and end tags
  (`"<someelement></someelement>"`) instead of using the
  empty-element tag (`"<someelement/>"`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer/serializeToString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer/serializeToString)

## See also

- [Parsing and serializing XML](../web-xml/Web-XML-Guides-Parsing_and_serializing_XML--cc0cd4a0df.md)
- Serializing to HTML: [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) and
  [Element.outerHTML](Web-API-Element-outerHTML--634aa33351.md)
- Parsing HTML or XML to create a DOM tree: [DOMParser](Web-API-DOMParser--0f73b0f75a.md)
