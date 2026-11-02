---
title: MDN — <xsl:decimal-format>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/decimal-format
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de450ea5085ee45d53dfd454c9b37d65bb67f1210e63c0ca0e4c96b99a22eb37
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 199
---

# MDN — <xsl:decimal-format>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/decimal-format) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/decimal-format/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/decimal-format/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `xslt-element`

## Reference text

The `<xsl:decimal-format>` element defines the characters and symbols that are to be used in converting numbers into strings using the `format-number( )` function.

## Syntax

```xml
<xsl:decimal-format
  name=NAME
  decimal-separator=CHARACTER
  grouping-separator=CHARACTER
  infinity=STRING
  minus-sign=CHARACTER
  NaN=STRING
  percent=CHARACTER
  per-mille=CHARACTER
  zero-digit=CHARACTER
  digit=CHARACTER
  pattern-separator=CHARACTER />
```

### Required Attributes

None.

### Optional Attributes

- `name`
  - : Specifies a name for this format.
- `decimal-separator`
  - : Specifies the decimal point character. The default is `.`.
- `grouping-separator`
  - : Specifies the thousands separator character. The default is `,`.
- `infinity`
  - : Specifies the string used to represent infinity. The default is the string `Infinity`.
- `minus-sign`
  - : Specifies the minus sign character. The default is the hyphen `-`.
- `NaN`
  - : Specifies the string used when the value is not a number. The default is the string `NaN`.
- `percent`
  - : Specifies the percentage sign character. The default is `%`.
- `per-mille`
  - : Specifies the per thousand character. The default is `‰`.
- `zero-digit`
  - : Specifies the digit zero character. The default is `0`.
- `digit`
  - : Specifies the character used in the format pattern to stand for a digit. The default is `#`.
- `pattern-separator`
  - : Specifies the character separating positive and negative subpatterns in a format pattern. The default is the semicolon `;`.

### Type

Top-level, must be the child of `<xsl:stylesheet>` or `<xsl:transform>`.

## Specifications

XSLT, section 12.3.

## Gecko support

Supported as of 1.0 (Mozilla 1.0, Netscape 7.0).
