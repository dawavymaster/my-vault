---
title: MDN — XML introduction
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/Guides/XML_introduction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f1947d771260d8020117cfe6449115c01f36478802f83a28b2b4f461dc04bcc1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 592
---

# MDN — XML introduction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](../glossary/Glossary-HTML--e5274ed210.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [HTML: HyperText Markup Language](../web-html/Web-HTML--861c0fcac6.md) · [MathML](../web-mathml/Web-MathML--414559e9bd.md) · [SVG: Scalable Vector Graphics](../web-svg/Web-SVG--08f1599d21.md) · [XSLT: Extensible Stylesheet Language Transformations](Web-XML-XSLT--440addf0b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/Guides/XML_introduction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/guides/xml_introduction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/guides/xml_introduction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

XML (Extensible Markup Language) is a markup language similar to [HTML](../glossary/Glossary-HTML--e5274ed210.md), but without predefined tags to use. Instead, you define your own tags designed specifically for your needs. This is a powerful way to store data in a format that can be stored, searched, and shared. Most importantly, since the fundamental format of XML is standardized, if you share or transmit XML across systems or platforms, either locally or over the internet, the recipient can still parse the data due to the standardized XML syntax.

There are many languages based on XML, including [XHTML](https://developer.mozilla.org/en-US/docs/Glossary/XHTML), [MathML](../web-mathml/Web-MathML--414559e9bd.md), [SVG](../web-svg/Web-SVG--08f1599d21.md), [RSS](https://developer.mozilla.org/en-US/docs/Glossary/RSS), and [RDF](https://developer.mozilla.org/en-US/docs/Glossary/RDF). You can also define your own.

## Structure of an XML document

The whole structure of XML and XML-based languages is built on [tag](https://developer.mozilla.org/en-US/docs/Glossary/tag)s.

### XML declaration

XML - declaration is not a tag. It is used for the transmission of the meta-data of a document.

```html
<?xml version="1.0" encoding="UTF-8"?>
```

#### Attributes

- `version`
  - : Used version XML in this document.
- `encoding`
  - : Used encoding in this document.

### Comments

```html
<!-- Comment -->
```

## "Correct" XML (valid and well-formed)

### Correct design rules

For an XML document to be correct, the following conditions must be fulfilled:

- Document must be well-formed.
- Document must conform to all XML syntax rules.
- Document must conform to semantic rules, which are usually set in an XML schema or a DTD (**[Document Type Definition](https://developer.mozilla.org/en-US/docs/Glossary/Doctype))**.

### Example

```xml
<?xml version="1.0" encoding="UTF-8"?>
<message>
    <warning>
        Hello World
    <!--missing </warning> -->
</message>
```

Now let's look at a corrected version of that same document:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<message>
    <warning>
         Hello World
    </warning>
</message>
```

A document that contains an undefined tag is invalid. For example, if we never defined the `<warning>` tag, the document above wouldn't be valid.

Most browsers offer a debugger that can identify poorly-formed XML documents.

## Character references

Like HTML, XML offers [character references](https://developer.mozilla.org/en-US/docs/Glossary/character%20reference) for referring to some special reserved characters (such as a greater than sign which is used for tags). There are five of these characters that you should know:

| Entity     | Character | Description                               |
| ---------- | --------- | ----------------------------------------- |
| &amp;lt;   | <         | Less than sign                            |
| &amp;gt;   | >         | Greater than sign                         |
| &amp;amp;  | &         | Ampersand                                 |
| &amp;quot; | "         | One double-quotation mark                 |
| &amp;apos; | '         | One apostrophe (or single-quotation mark) |

Even though there are only 5 declared character references, or entities, more can be added using the document's [Document Type Definition](https://developer.mozilla.org/en-US/docs/Glossary/Doctype). For example, to create a new `&warning;` entity, you can do this:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE body [
  <!ENTITY warning "Warning: Something bad happened... please refresh and try again.">
]>
<body>
  <message> &warning; </message>
</body>
```

You can also use numeric character references to specify special characters; for example, \&#xA9; is the "©" symbol.

## Displaying XML

XML is usually used for descriptive purposes, but there are ways to display XML data. If you don't define a specific way for the XML to be rendered, the raw XML is displayed in the browser.

One way to style XML output is to specify [CSS](../web-css/Web-CSS--2f6ea8623d.md) to apply to the document using the `xml-stylesheet` processing instruction.

```xml
<?xml-stylesheet type="text/css" href="stylesheet.css"?>
```

There is also another more powerful way to display XML: the **Extensible Stylesheet Language Transformations** ([XSLT](Web-XML-XSLT--440addf0b8.md)) which can be used to transform XML into other languages such as HTML. This makes XML incredibly versatile.

```xml
<?xml-stylesheet type="text/xsl" href="transform.xsl"?>
```

## Recommendations

This article is obviously only a very brief introduction to what XML is, with a few small examples and references to get you started. For more details about XML, you should look around on the Web for more in-depth articles.

Learning the HyperText Markup Language ([HTML](../web-html/Web-HTML--861c0fcac6.md)) will help you better understand XML.

## See also

- [XML.com](https://www.xml.com/)
- [Extensible Markup Language (XML) @ W3.org](https://www.w3.org/XML/)
- [Using XML: A List Apart](https://alistapart.com/article/usingxml/)
