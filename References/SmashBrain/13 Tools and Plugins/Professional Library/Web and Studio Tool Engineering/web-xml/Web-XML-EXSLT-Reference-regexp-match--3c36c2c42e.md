---
title: MDN — regexp:match()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/regexp/match
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6caec38f32a469acbe4307e645515ec7d1b6a780cb4cc6cc33ec9f917532a212
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — regexp:match()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/XML/EXSLT/Reference/regexp/match) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/exslt/reference/regexp/match/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/xml/exslt/reference/regexp/match/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `exslt-function`

## Reference text

`regexp:match()` performs regular expression matching on a string, returning the submatches found as a result.

## Syntax

```plain
regexp:match(targetString, regExpString[, flagsString])
```

### Parameters

- `targetString`
  - : The string to perform regular expression matching upon.
- `regExpString`
  - : The JavaScript style regular expression to evaluate.
- `flagsString` *[optional]*
  - : An optional string containing character flags.

The character flags are:

- `g`
  - : Global match. The submatches from every match in the string are returned. If this flag isn't specified, only the submatches from the first match are returned.
- `i`
  - : Case-insensitive match. If this flag is specified, the match is performed in a case-insensitive fashion.

### Return value

A node set of `match` elements, each of which has the string value equal to a portion of the first parameter string as captured by the regular expression. If the match isn't a global one, the first match element has the value of the portion of the string matched by the entire regular expression.

For example:

```xml
<xsl:for-each select="regExp:match('https://developer.mozilla.org/en/docs/Firefox_3_for_developers',
                                   '(\w+):\/\/([^/:]+)(:\d*)?([^# ]*)')">
   Part <xsl:value-of select="position()" /> = <xsl:value-of select="." />
</xsl:for-each>
```

This code generates the following output:

```plain
Part 1 = https://developer.mozilla.org/en/docs/Firefox_3_for_developers
Part 2 = https
Part 3 = developer.mozilla.org
Part 4 =
Part 5 = /en/docs/Firefox_3_for_developers
```

## Specifications

[EXSLT - REGEXP:MATCH](https://exslt.github.io/regexp/functions/match/index.html)
