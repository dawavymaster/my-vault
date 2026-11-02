---
title: MDN — <xsl:sort>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/sort
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9fb3d5cbabc5f533aac89a12811b2039b3104c2292c87e3074ef5925bd653d4b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 150
---

# MDN — <xsl:sort>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/sort) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/sort/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/sort/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `xslt-element`

## Reference text

The `<xsl:sort>` element defines a sort key for nodes selected by `<xsl:apply-templates>` or `<xsl:for-each>` and determines the order in which they are processed.

## Syntax

```xml
<xsl:sort
  select=EXPRESSION
  order="ascending" | "descending"
  case-order="upper-first" | "lower-first"
  lang=XML:LANG-CODE
  data-type="text" | "number" />
```

### Required Attributes

None.

### Optional Attributes

- `select`
  - : Uses an XPath expression to specify the nodes to be sorted.
- `order`
  - : Specifies whether the nodes should be processed in `ascending` or `descending` order. The default is `ascending`.
- `case-order`
  - : Indicates whether upper- or lowercase letters are to be ordered first. The allowable values are `upper-first` and `lower-first`.
- `lang`
  - : Specifies which language is to be used by the sort.
- `data-type`
  - : Defines whether items are to be ordered alphabetically or numerically. The allowable values are `text` and `number` with `text` being the default.

### Type

Subinstruction, always appears as a child of \<xsl:for-each>, where it must appear before the template proper or of \<xsl:apply-templates>.

## Specifications

XSLT, section10.

## Gecko support

Supported.
