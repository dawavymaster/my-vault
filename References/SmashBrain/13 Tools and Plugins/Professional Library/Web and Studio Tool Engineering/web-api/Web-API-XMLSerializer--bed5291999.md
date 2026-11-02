---
title: MDN — XMLSerializer
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c535a8a2e71c4c348e40f3df7e40546228e542ba2a1c75217eb0efdef5f22abd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — XMLSerializer

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMParser](Web-API-DOMParser--0f73b0f75a.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [Document: importNode() method](Web-API-Document-importNode--cf79120407.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: insertAdjacentElement() method](Web-API-Element-insertAdjacentElement--778247ff7c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlserializer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlserializer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XMLSerializer`

## Reference text

The `XMLSerializer` interface provides the [serializeToString()](Web-API-XMLSerializer-serializeToString--b2836acb92.md) method to construct an XML string representing a [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) tree.

> [!NOTE]
> The resulting XML string is not guaranteed to be well-formed XML.

## Constructor

- [XMLSerializer()](https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer/XMLSerializer)
  - : Creates a new `XMLSerializer` object.

## Instance methods

- [serializeToString()](Web-API-XMLSerializer-serializeToString--b2836acb92.md)
  - : Returns the serialized subtree of a string.

## Examples

### Serializing XML into a string

This example just serializes an entire document into a string containing XML.

```js
const s = new XMLSerializer();
const str = s.serializeToString(document);
saveXML(str);
```

This involves creating a new `XMLSerializer` object, then passing the [Document](Web-API-Document--50ea3a2869.md) to be serialized into [serializeToString()](Web-API-XMLSerializer-serializeToString--b2836acb92.md), which returns the XML equivalent of the document. `saveXML()` represents a function that would then save the serialized string.

### Inserting nodes into a DOM based on XML

This example uses the [Element.insertAdjacentHTML()](Web-API-Element-insertAdjacentHTML--f4d504e532.md) method to insert a new DOM [Node](Web-API-Node--b814dc1657.md) into the body of the [Document](Web-API-Document--50ea3a2869.md), based on XML created by serializing an [Element](Web-API-Element--269bf6482f.md) object.

> [!NOTE]
> In the real world, you should usually instead call [importNode()](Web-API-Document-importNode--cf79120407.md) method to import the new node into the DOM, then call one of the following methods to add the node to the DOM tree:
>
> - The [Element.append()](https://developer.mozilla.org/en-US/docs/Web/API/Element/append)/[Element.prepend()](https://developer.mozilla.org/en-US/docs/Web/API/Element/prepend) and [Document.append()](https://developer.mozilla.org/en-US/docs/Web/API/Document/append)/[Document.prepend()](https://developer.mozilla.org/en-US/docs/Web/API/Document/prepend) methods.
> - The [Element.replaceWith](https://developer.mozilla.org/en-US/docs/Web/API/Element/replaceWith) method (to replace an existing node with the new one)
> - The [Element.insertAdjacentElement()](Web-API-Element-insertAdjacentElement--778247ff7c.md) method.

Because `insertAdjacentHTML()` accepts a string and not a `Node` as its second parameter, `XMLSerializer` is used to first convert the node into a string.

```js
const inp = document.createElement("input");
const XMLS = new XMLSerializer();
const inpSerialized = XMLS.serializeToString(inp); // First convert DOM node into a string

// Insert the newly created node into the document's body
document.body.insertAdjacentHTML("afterbegin", inpSerialized);
```

The code creates a new [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element by calling [Document.createElement()](Web-API-Document-createElement--9564d3a467.md), then serializes it into XML using [serializeToString()](Web-API-XMLSerializer-serializeToString--b2836acb92.md).

Once that's done, `insertAdjacentHTML()` is used to insert the `<input>` element into the DOM.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLSerializer)

## See also

- [Parsing and serializing XML](../web-xml/Web-XML-Guides-Parsing_and_serializing_XML--cc0cd4a0df.md)
- [DOMParser](Web-API-DOMParser--0f73b0f75a.md)
