---
title: MDN — EXSLT
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2bce64a1a34146e8526b9d873f467e0b27285a197c2a097d68dd1102b3adce0e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 406
---

# MDN — EXSLT

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [regexp:match()](Web-XML-EXSLT-Reference-regexp-match--3c36c2c42e.md) · [XSLT: Extensible Stylesheet Language Transformations](Web-XML-XSLT--440addf0b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/exslt/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/exslt/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

EXSLT is a set of extensions to [XSLT](Web-XML-XSLT--440addf0b8.md) organized into modules that provide functions for performing transformations on an XML document.
To use an EXSLT function, you need to declare the namespace the function is in, and then use the appropriate prefix when calling the function.

To use the regular expressions package, for example:

```xml
<xsl:stylesheet version="1.0"
                xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
                xmlns:regexp="http://exslt.org/regular-expressions">
  <xsl:template match="/">
    <!-- … -->
    <xsl:value-of select="regexp:replace(/root/@value, 'before', 'gi', 'AFTER')"/>
    <!-- … -->
  </xsl:template>
</xsl:stylesheet>
```

## Reference

The [EXSLT reference](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference) describes namespaces and functions for common operations, math, regular expressions, set manipulation, and string manipulation.

### Common

The EXSLT Common package provides basic functions that expand upon the capabilities of XSLT. The namespace for the Common package is `http://exslt.org/common`.

- [`exsl:node-set()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/exsl/node-set)
- [`exsl:object-type()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/exsl/object-type)

### Math

The EXSLT Math package provides functions for working with numeric values and comparing nodes. The namespace for the Math package is `http://exslt.org/math`.

- [`math:highest()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/math/highest)
- [`math:lowest()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/math/lowest)
- [`math:max()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/math/max)
- [`math:min()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/math/min)

### Regular expressions

The EXSLT Regular Expressions package provides functions that allow testing, matching, and replacing text using JavaScript style regular expressions.
The EXSLT Regular Expressions namespace is `http://exslt.org/regular-expressions`.

- [`regexp:match()`](Web-XML-EXSLT-Reference-regexp-match--3c36c2c42e.md)
- [`regexp:replace()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/regexp/replace)
- [`regexp:test()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/regexp/test)

### Sets

The EXSLT Sets package offers functions that let you perform set manipulation. The namespace for these functions is `http://exslt.org/sets`.

- [`set:difference()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/set/difference)
- [`set:distinct()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/set/distinct)
- [`set:intersection()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/set/intersection)
- [`set:has-same-node()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/set/has-same-node)
- [`set:leading()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/set/leading)
- [`set:trailing()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/set/trailing)

### Strings

The EXSLT Strings package provides functions that allow the manipulation of strings. The namespace for the Strings package is `http://exslt.org/strings`.

- [`str:concat()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/str/concat)
- [`str:split()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/str/split)
- [`str:tokenize()`](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/str/tokenize)

## See also

- [EXSLT website](https://exslt.github.io/)
