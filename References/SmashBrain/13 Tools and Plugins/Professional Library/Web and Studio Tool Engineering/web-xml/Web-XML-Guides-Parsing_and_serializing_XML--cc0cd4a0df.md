---
title: MDN — Parsing and serializing XML
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/Guides/Parsing_and_serializing_XML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e28d97dbee022da94fe466fd29d4300ce07ccd8a2d3751c7441558ef99bdec19
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 477
---

# MDN — Parsing and serializing XML

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [DOMParser](../web-api/Web-API-DOMParser--0f73b0f75a.md) · [DOMParser: parseFromString() method](../web-api/Web-API-DOMParser-parseFromString--824d715fb4.md) · [Document](../web-api/Web-API-Document--50ea3a2869.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [Element: innerHTML property](../web-api/Web-API-Element-innerHTML--b180a10802.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/Guides/Parsing_and_serializing_XML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/guides/parsing_and_serializing_xml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/guides/parsing_and_serializing_xml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

At times, you may need to parse [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) content and convert it into a [DOM](https://developer.mozilla.org/en-US/docs/Glossary/DOM) tree, or, conversely, serialize an existing DOM tree into XML. In this article, we'll look at the objects provided by the web platform to make the common tasks of serializing and parsing XML easy.

- [XMLSerializer](../web-api/Web-API-XMLSerializer--bed5291999.md)
  - : Serializes DOM trees, converting them into strings containing XML.
- [DOMParser](../web-api/Web-API-DOMParser--0f73b0f75a.md)
  - : Constructs a DOM tree by parsing a string containing XML, returning a [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument) or [Document](../web-api/Web-API-Document--50ea3a2869.md) as appropriate based on the input data.
- [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md)
  - : Loads content from a URL. XML content is returned as a text string which you can parse using `DOMParser`.
- [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)
  - : The precursor to `fetch()`. Unlike the `fetch()` API, `XMLHttpRequest` can return a resource as a `Document`, via its [responseXML](../web-api/Web-API-XMLHttpRequest-responseXML--b1fdfa4daf.md) property.
- [XPath](Web-XML-XPath--ac7adad541.md)
  - : A technology for creating strings that contain addresses for specific portions of an XML document, and locating XML nodes based on those addresses.

## Creating an XML document

Using one of the following approaches to create an XML document (which is an instance of [Document](../web-api/Web-API-Document--50ea3a2869.md)).

### Parsing strings into DOM trees

This example converts an XML fragment in a string into a DOM tree using a [DOMParser](../web-api/Web-API-DOMParser--0f73b0f75a.md):

```js
const xmlStr = '<q id="a"><span id="b">hey!</span></q>';
const parser = new DOMParser();
const doc = parser.parseFromString(xmlStr, "application/xml");
// print the name of the root element or error message
const errorNode = doc.querySelector("parsererror");
if (errorNode) {
  console.log("error while parsing");
} else {
  console.log(doc.documentElement.nodeName);
}
```

### Parsing URL-addressable resources into DOM trees

#### Using fetch

Here is sample code that reads and parses a URL-addressable XML file into a DOM tree:

```js
fetch("example.xml")
  .then((response) => response.text())
  .then((text) => {
    const parser = new DOMParser();
    const doc = parser.parseFromString(text, "text/xml");
    console.log(doc.documentElement.nodeName);
  });
```

This code fetches the resource as a text string, then uses [DOMParser.parseFromString()](../web-api/Web-API-DOMParser-parseFromString--824d715fb4.md) to construct an [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument).

If the document is [HTML](../glossary/Glossary-HTML--e5274ed210.md), the code shown above will return a [Document](../web-api/Web-API-Document--50ea3a2869.md). If the document is XML, the resulting object is actually an `XMLDocument`. The two types are essentially the same; the difference is largely historical, although differentiating has some practical benefits as well.

> [!NOTE]
> There is in fact an [HTMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument) interface as well, but it is not necessarily an independent type. In some browsers it is, while in others it is an alias for the `Document` interface.

## Serializing an XML document

Given a [Document](../web-api/Web-API-Document--50ea3a2869.md), you can serialize the document's DOM tree back into XML using the [XMLSerializer.serializeToString()](../web-api/Web-API-XMLSerializer-serializeToString--b2836acb92.md) method.

Use the following approaches to serialize the contents of the XML document you created in the previous section.

### Serializing DOM trees to strings

First, create a DOM tree as described in [Using the Document Object Model](../web-api/Web-API-Document_Object_Model--aeb1a18583.md). Alternatively, use a DOM tree obtained from [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md).

To serialize the DOM tree `doc` into XML text, call [XMLSerializer.serializeToString()](../web-api/Web-API-XMLSerializer-serializeToString--b2836acb92.md):

```js
const serializer = new XMLSerializer();
const xmlStr = serializer.serializeToString(doc);
```

### Serializing HTML documents

If the DOM you have is an HTML document, you can serialize using `serializeToString()`, but there is another option that many find simpler: use the [Element.innerHTML](../web-api/Web-API-Element-innerHTML--b180a10802.md) property (if you want just the descendants of the specified node) or the [Element.outerHTML](../web-api/Web-API-Element-outerHTML--634aa33351.md) property if you want the node and all its descendants.

```js
const docInnerHtml = document.documentElement.innerHTML;
```

As a result, `docInnerHtml` is a string containing the HTML of the contents of the document; that is, the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element's contents.

You can get HTML corresponding to the `<body>` _and_ its descendants with this code:

```js
const docOuterHtml = document.documentElement.outerHTML;
```

## See also

- [XPath](Web-XML-XPath--ac7adad541.md)
- [fetch()](../web-api/Web-API-Window-fetch--920006feb5.md)
- [XMLHttpRequest](../web-api/Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [Document](../web-api/Web-API-Document--50ea3a2869.md), [XMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/XMLDocument), and [HTMLDocument](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDocument)
