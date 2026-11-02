---
title: 'MDN — XSLT: Extensible Stylesheet Language Transformations'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XSLT
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a080246b659b636c755770372a026919924ffebdbd18f9887fd070d97b8834d3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 377
---

# MDN — XSLT: Extensible Stylesheet Language Transformations

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md) · [XML introduction](Web-XML-Guides-XML_introduction--8f22d218c4.md) · [XPath](Web-XML-XPath--ac7adad541.md) · [Common XSLT Errors](Web-XML-XSLT-Guides-Common_errors--cf7ff1bcb6.md) · [PI Parameters](Web-XML-XSLT-Guides-PI_Parameters--c0c2f75f40.md) · [Transforming XML with XSLT](Web-XML-XSLT-Guides-Transforming_XML_with_XSLT--3f40a9dde8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

**Extensible Stylesheet Language Transformations (XSLT)** is an [XML](Web-XML-Guides-XML_introduction--8f22d218c4.md)-based language used, in conjunction with specialized processing software, for the transformation of XML documents.

Although the process is referred to as "transformation", the original document is not changed; rather, a new XML document is created based on the content of an existing document. Then, the new document may be serialized (output) by the processor in standard XML syntax or in another format, such as [HTML](../web-html/Web-HTML--861c0fcac6.md) or plain text.

XSLT is most often used to convert data between different XML schemas or to convert XML data into web pages or PDF documents.

## Reference

The [XSLT reference](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference) provides detailed information about XSLT, including the available elements.

- [XSLT elements reference](Web-XML-XSLT-Reference-Element--84080ac1db.md)
  - : This page describes XSLT elements, focusing on top-level elements used in `<xsl:stylesheet>` or `<xsl:transform>` and instructions for templates.
    It also briefly covers literal result elements (LREs), which copy non-instruction elements like `<hr>` directly to the output, and attribute value templates that use XPath expressions to set attribute values.

## Guides

The [XSLT guides](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Guides) describe how to transform XML, how to use PI parameters, and common XSLT errors.

- [Transforming XML with XSLT](Web-XML-XSLT-Guides-Transforming_XML_with_XSLT--3f40a9dde8.md)
  - : XSLT allows a stylesheet author to transform a primary XML document in two significant ways: manipulating and sorting the content, including a wholesale reordering of it if so desired, and transforming the content into a different format.
- [Specifying parameters using processing instructions](Web-XML-XSLT-Guides-PI_Parameters--c0c2f75f40.md)
  - : Firefox allows stylesheet parameters to be specified when using the `<?xml-stylesheet?>` processing instruction. This is done using the `<?xslt-param?>` PI described in this document.
- [Common XSLT Errors](Web-XML-XSLT-Guides-Common_errors--cf7ff1bcb6.md)
  - : This article lists some common problems using XSLT in Firefox.

## See also

- [XML](https://developer.mozilla.org/en-US/docs/Web/XML)
- [XPath](Web-XML-XPath--ac7adad541.md)
- [XSLT Introduction](https://www.w3schools.com/xml/xsl_intro.asp) how to use XSLT to transform XML documents into other formats, like XHTML on w3schools.com
- [What is XSLT?](https://www.xml.com/pub/a/2000/08/holman/) introduction to XSLT and XPath, assuming no prior knowledge of the technologies
