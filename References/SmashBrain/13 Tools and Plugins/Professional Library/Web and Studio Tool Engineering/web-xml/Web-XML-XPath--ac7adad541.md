---
title: MDN — XPath
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XPath
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d738b13eed74d830649f78748bb84afe7fae707e15b952f23c6c7b4d048a5b50
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 376
---

# MDN — XPath

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: getElementById() method](../web-api/Web-API-Document-getElementById--c9318a2dca.md) · [Document: querySelectorAll() method](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) · [Document Object Model (DOM)](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) · [Node: childNodes property](../web-api/Web-API-Node-childNodes--569be46329.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md) · [SVG: Scalable Vector Graphics](../web-svg/Web-SVG--08f1599d21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XPath) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xpath/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

XPath stands for XML Path Language. It uses a non-XML syntax to provide a flexible way of addressing (pointing to) different parts of an [XML](Web-XML-Guides-XML_introduction--8f22d218c4.md) document. It can also be used to test addressed nodes within a document to determine whether they match a pattern or not.

XPath is mainly used in [XSLT](Web-XML-XSLT--440addf0b8.md), but can also be used as a much more powerful way of navigating through the [DOM](../web-api/Web-API-Document_Object_Model--aeb1a18583.md) of any XML-like language document using [XPathExpression](https://developer.mozilla.org/en-US/docs/Web/API/XPathExpression), such as [HTML](../web-html/Web-HTML--861c0fcac6.md) and [SVG](../web-svg/Web-SVG--08f1599d21.md), instead of relying on the [Document.getElementById()](../web-api/Web-API-Document-getElementById--c9318a2dca.md) or [Document.querySelectorAll()](../web-api/Web-API-Document-querySelectorAll--02146c012d.md) methods, the [Node.childNodes](../web-api/Web-API-Node-childNodes--569be46329.md) properties, and other DOM Core features.

XPath uses a path notation (as in URLs) for navigating through the hierarchical structure of an XML document. It uses a non-XML syntax so that it can be used in URIs and XML attribute values.

## Guides

The [XPath guides](https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Guides) cover practical snippets and describe how to use XPath in JavaScript.

- [Introduction to using XPath in JavaScript](Web-XML-XPath-Guides-Introduction_to_using_XPath_in_JavaScript--c089d8e7f7.md)
  - : Describes a non-XSLT use of XPath.
- [XPath snippets](Web-XML-XPath-Guides-Snippets--6507fa5991.md)
  - : These are JavaScript utility functions, that can be used in your own code, based on XPath APIs.

## Reference

The [XPath reference](https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Reference) covers all XPath axes and functions documented on MDN.

- [XPath:Axes](Web-XML-XPath-Reference-Axes--59b65b6691.md)
  - : List and definition of the axes defined in the XPath specification. Axes are used to describe the relationships between nodes.
- [XPath:Functions](https://developer.mozilla.org/en-US/docs/Web/XML/XPath/Reference/Functions)
  - : List and description of the core XPath functions and XSLT-specific additions to XPath.

## See also

- [XSLT](Web-XML-XSLT--440addf0b8.md), [XML](https://developer.mozilla.org/en-US/docs/Web/XML), [DOM](../web-api/Web-API-Document_Object_Model--aeb1a18583.md)
- [Transforming XML with XSLT](Web-XML-XSLT-Guides-Transforming_XML_with_XSLT--3f40a9dde8.md)
- [Comparison of CSS Selectors and XPath](Web-XML-XPath-Guides-Comparison_with_CSS_selectors--815b4b4630.md)
- [What is XSLT?](https://www.xml.com/pub/a/2000/08/holman/) introduces XSLT and XPath, including background, context, structure, concepts, and terminology - xml.com (2000)
- [XPath tester](https://extendsclass.com/xpath-tester.html) online XPath Builder/Debugger
