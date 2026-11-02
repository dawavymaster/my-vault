---
title: MDN — <xsl:output>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/output
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ce1b146acc3c2b5dbe3a5fe4e68d676cfeb344f7e4a2d7897385a1ff870898f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — <xsl:output>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/output) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/output/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/output/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `xslt-element`

## Reference text

The `<xsl:output>` element controls the characteristics of the output document. To function correctly in Netscape, this element, with the method attribute, must be used. As of 7.0, `method="text"` works as expected.

## Syntax

```xml
<xsl:output
  method="xml" | "html" | "text"
  version=STRING
  encoding=STRING
  omit-xml-declaration="yes" | "no"
  standalone="yes" | "no"
  doctype-public=STRING
  doctype-system=STRING
  cdata-section-elements=LIST-OF-NAMES
  indent="yes" | "no"
  media-type=STRING />
```

### Required Attributes

None.

### Optional Attributes

- `method`
  - : Specifies output format.
- `version`
  - : Specifies the value of the version attribute of the XML or HTML declaration in the output document. This attribute is only used when `method="html"` or `method="xml"`.
- `encoding`
  - : Specifies the value of the `encoding` attribute in the output document.
- `omit-xml-declaration`
  - : Indicates whether or not to include an XML declaration in the output. Acceptable values are `yes` or `no`.
- `standalone` (Not supported.)
  - : If present, indicates that a standalone declaration should occur in the output document and gives its value. Acceptable values are `yes` or `no`.
- `doctype-public`
  - : Specifies the value of the `PUBLIC` attribute of the `DOCTYPE` declaration in the output document.
- `doctype-system`
  - : Specifies the value of the `SYSTEM` attribute of the `DOCTYPE` declaration in the output document.
- `cdata-section-elements`
  - : Lists elements whose text contents should be written as `CDATA` sections. Elements should be whitespace separated.
- `indent` (Not supported.)
  - : Specifies if the output should be indented to indicate its hierarchic structure.
- `media-type` (Not supported.)
  - : Specifies the output document MIME type.

### Type

Top-level, must be the child of `<xsl:stylesheet>` or `<xsl:transform>`.

## Specifications

XSLT, section 16.

## Gecko support

Partial support. See comments above.
