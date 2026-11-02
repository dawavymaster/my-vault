---
title: MDN — <xsl:stylesheet>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/stylesheet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 411cd62ee18a77de5de039cadc960c54f437cf3a1e6abe93a8865272c71fb138
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 337
---

# MDN — <xsl:stylesheet>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<xsl:template>](Web-XML-XSLT-Reference-Element-template--322d4c12eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/stylesheet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/stylesheet/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/stylesheet/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `xslt-element`

## Reference text

The `<xsl:stylesheet>` element (or the equivalent `<xsl:transform>` element) is the outermost element of a stylesheet.

## Namespace Declaration

A pseudo-attribute required to identify the document as an XSLT stylesheet. Typically this is `xmlns:xsl="http://www.w3.org/1999/XSL/Transform"`.

## Syntax

```xml
<xsl:stylesheet
  version="NUMBER"
  xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
  id="NAME"
  extension-element-prefixes="LIST-OF-NAMES"
  exclude-result-prefixes="LIST-OF-NAMES">
    ENTIRE STYLESHEET
</xsl:stylesheet>
```

### Required Attributes

- `version`
  - : Specifies the version of XSLT required by this stylesheet.

### Optional Attributes

- `exclude-result-prefixes`
  - : Specifies any namespace used in this document that should not be sent to the output document. The list is whitespace separated.
- `extension-element-prefixes`
  - : Specifies a space-separated list of any namespace prefixes for extension elements in this document.
- `default-collation`
  - : Specifies the default collation used by all [XPath](https://developer.mozilla.org/en-US/docs/Glossary/XPath) expressions appearing in attributes or text value templates that have the element as an ancestor, unless overridden by another `default-collation` attribute on an inner element. It also determines the collation used by certain XSLT constructs (such as [`<xsl:key>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/key) and `<xsl:for-each-group>`) within its scope.
- `default-mode`
  - : Defines the default value for the `mode` attribute of all [`<xsl:template>`](Web-XML-XSLT-Reference-Element-template--322d4c12eb.md) and [`<xsl:apply-templates>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/apply-templates) elements within its scope.
- `default-validation`
  - : Defines the default value of the `validation` attribute of all relevant instructions appearing within its scope.
- `expand-text`
  - : Determines whether descendant text nodes of the element are treated as text value templates.
- `id`
  - : Specifies an `id` for this stylesheet. This is most often used when the stylesheet is embedded in another XML document.
- `input-type-annotations`
  - : Specifies whether type annotations are stripped from the element so the same results are produced whether the source documents have been validated against a schema or not.
- `use-when`
  - : Determines whether the element and all the nodes that have it as ancestor are excluded from the stylesheet.
- `xpath-default-namespace`
  - : Specifies the namespace that will be used if the element name is unprefixed or an unprefixed type name within an XPath expression.

### Type

Required outermost element of stylesheet.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/stylesheet)
