---
title: MDN — DOMParser
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMParser
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5caa03c37eb26610e3e864f0ef00a24b8c19737ef0953dbaa2f0ea44c69606b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 193
---

# MDN — DOMParser

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Block-level content](../glossary/Glossary-Block-level_content--87c8df3077.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [DOMParser: parseFromString() method](Web-API-DOMParser-parseFromString--824d715fb4.md) · [Document](Web-API-Document--50ea3a2869.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: outerHTML property](Web-API-Element-outerHTML--634aa33351.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domparser/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domparser/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DOMParser`

## Reference text

The **`DOMParser`** interface provides the ability to parse [XML](https://developer.mozilla.org/en-US/docs/Glossary/XML) or [HTML](../glossary/Glossary-HTML--e5274ed210.md) source code from a string into a DOM [Document](Web-API-Document--50ea3a2869.md).

You can perform the opposite operation—converting a DOM tree into XML or HTML source—using the [XMLSerializer](Web-API-XMLSerializer--bed5291999.md) interface.

In the case of an HTML document, you can also replace portions of the DOM with new DOM trees built from HTML by setting the value of the [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) and [outerHTML](Web-API-Element-outerHTML--634aa33351.md) properties. These properties can also be read to fetch HTML fragments corresponding to the corresponding DOM subtree.

Note that [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) can parse XML and HTML directly from a URL-addressable resource, returning a `Document` in its [response](Web-API-XMLHttpRequest-response--22db6a9413.md) property.

> [!NOTE]
> Be aware that [block-level elements](../glossary/Glossary-Block-level_content--87c8df3077.md) like `<p>` will be automatically closed if another block-level element is nested inside and therefore parsed before the closing `</p>` tag.

## Constructor

- [DOMParser()](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser/DOMParser)
  - : Creates a new `DOMParser` object.

## Instance methods

- [DOMParser.parseFromString()](Web-API-DOMParser-parseFromString--824d715fb4.md)
  - : Parses an input [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance or string as HTML or XML and returns a [Document](Web-API-Document--50ea3a2869.md).

## Examples

The documentation for [DOMParser.parseFromString()](Web-API-DOMParser-parseFromString--824d715fb4.md), this interface's only method, contains examples for parsing XML, SVG, and HTML strings.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMParser)

## See also

- [Parsing and serializing XML](../web-xml/Web-XML-Guides-Parsing_and_serializing_XML--cc0cd4a0df.md)
- [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [XMLSerializer](Web-API-XMLSerializer--bed5291999.md)
- [JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) - counterpart for [JSON](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md) documents.
