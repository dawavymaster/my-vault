---
title: MDN — XSLT elements reference
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49304dea6cb0f611c117afa5019aa4dba0a5b2709a445fd9c88acd5add2d0fa0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 677
---

# MDN — XSLT elements reference

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [<xsl:decimal-format>](Web-XML-XSLT-Reference-Element-decimal-format--fd04583570.md) · [<xsl:number>](Web-XML-XSLT-Reference-Element-number--d43e4ef6ef.md) · [<xsl:output>](Web-XML-XSLT-Reference-Element-output--97f03ba831.md) · [<xsl:sort>](Web-XML-XSLT-Reference-Element-sort--3e44a6d30d.md) · [<xsl:stylesheet>](Web-XML-XSLT-Reference-Element-stylesheet--8d9957a080.md) · [<xsl:template>](Web-XML-XSLT-Reference-Element-template--322d4c12eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/xslt/reference/element/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

There are two types of elements discussed here: top-level elements and instructions. A top-level element must appear as the child of either `<xsl:stylesheet>` or `<xsl:transform>`. An instruction, on the other hand, is associated with a template. A stylesheet may include several templates. A third type of element, not discussed here, is the literal result element (LRE). An LRE also appears in a template. It consists of any non-instruction element that should be copied as-is to the result document, for example, an `<hr>` element in an HTML conversion stylesheet.

On a related note, any attribute in an LRE and some attributes of a limited number of XSLT elements can also include what is known as an attribute value template. An attribute value template is a string that includes an embedded XPath expression which is used to specify the value of an attribute. At run-time the expression is evaluated and the result of the evaluation is substituted for the XPath expression. For example, assume that a variable `image-dir` is defined as follows:

```xml
<xsl:variable name="image-dir">/images</xsl:variable>
```

The expression to be evaluated is placed inside curly braces:

```xml
<img src="{$image-dir}/mygraphic.jpg"/>
```

This would result in the following:

```xml
<img src="/images/mygraphic.jpg"/>
```

The element annotations that follow include a description, a syntax listing, a list of required and optional attributes, a description of type and position, its source in the W3C Recommendation and an explanation of the degree of present Gecko support.

- [`<xsl:apply-imports>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/apply-imports)
- [`<xsl:apply-templates>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/apply-templates)
- [`<xsl:attribute>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/attribute)
- [`<xsl:attribute-set>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/attribute-set)
- [`<xsl:call-template>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/call-template)
- [`<xsl:choose>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/choose)
- [`<xsl:comment>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/comment)
- [`<xsl:copy>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/copy)
- [`<xsl:copy-of>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/copy-of)
- [`<xsl:decimal-format>`](Web-XML-XSLT-Reference-Element-decimal-format--fd04583570.md)
- [`<xsl:element>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/element)
- [`<xsl:fallback>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/fallback) _(not supported)_
- [`<xsl:for-each>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/for-each)
- [`<xsl:if>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/if)
- [`<xsl:import>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/import) _(mostly supported)_
- [`<xsl:include>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/include)
- [`<xsl:key>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/key)
- [`<xsl:message>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/message)
- [`<xsl:namespace-alias>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/namespace-alias) _(not supported)_
- [`<xsl:number>`](Web-XML-XSLT-Reference-Element-number--d43e4ef6ef.md) _(partially supported)_
- [`<xsl:otherwise>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/otherwise)
- [`<xsl:output>`](Web-XML-XSLT-Reference-Element-output--97f03ba831.md) _(partially supported)_
- [`<xsl:param>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/param)
- [`<xsl:preserve-space>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/preserve-space)
- [`<xsl:processing-instruction>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/processing-instruction)
- [`<xsl:sort>`](Web-XML-XSLT-Reference-Element-sort--3e44a6d30d.md)
- [`<xsl:strip-space>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/strip-space)
- [`<xsl:stylesheet>`](Web-XML-XSLT-Reference-Element-stylesheet--8d9957a080.md) _(partially supported)_
- [`<xsl:template>`](Web-XML-XSLT-Reference-Element-template--322d4c12eb.md)
- [`<xsl:text>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/text) _(partially supported)_
- [`<xsl:transform>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/transform)
- [`<xsl:value-of>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/value-of) _(partially supported)_
- [`<xsl:variable>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/variable)
- [`<xsl:when>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/when)
- [`<xsl:with-param>`](https://developer.mozilla.org/en-US/docs/Web/XML/XSLT/Reference/Element/with-param)
