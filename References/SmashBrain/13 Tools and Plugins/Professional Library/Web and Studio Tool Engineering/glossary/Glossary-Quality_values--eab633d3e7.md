---
title: MDN — Quality values
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Quality_values
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 213c3c3180173c1936be19dee9dd20bcf8e25864a2141d5dd20ebffaba039fae
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 206
---

# MDN — Quality values

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) · [Accept header](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md) · [Accept-Encoding header](../web-http/Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md) · [Accept-Language header](../web-http/Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md) · [TE header](../web-http/Web-HTTP-Reference-Headers-TE--84610e6a74.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Quality_values) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/quality_values/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/quality_values/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Quality values**, or _q-values_ and _q-factors_, are used to describe the order of priority of values in a comma-separated list. It is a special syntax allowed in some [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) and in HTML.

The importance of a value is marked by the suffix `';q='` immediately followed by a value between `0` and `1` included, with up to three decimal digits, the highest value denoting the highest priority. When not present, the default value is `1`.

## Examples

The following syntax

```http
text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8
```

indicates the order of priority:

| Value                                   | Priority |
| --------------------------------------- | -------- |
| `text/html` and `application/xhtml+xml` | `1.0`    |
| `application/xml`                       | `0.9`    |
| `*/*`                                   | `0.8`    |

If there is no priority defined for the first two values, the order in the list is irrelevant. Nevertheless, with the same quality, more specific values have priority over less specific ones:

```http
text/html;q=0.8,text/*;q=0.8,*/*;q=0.8
```

| Value       | Priority                      |
| ----------- | ----------------------------- |
| `text/html` | `0.8` (but totally specified) |
| `text/*`    | `0.8` (partially specified)   |
| `*/*`       | `0.8` (not specified)         |

Some syntax, like the one of [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md), allow additional specifiers like `text/html;level=1`. These increase the specificity of the value. Their use is extremely rare.

## More information

- [HTTP headers](../web-http/Web-HTTP-Reference-Headers--37f11ec82c.md) using q-values in their syntax: [Accept](../web-http/Web-HTTP-Reference-Headers-Accept--9b35a58863.md), [Accept-Encoding](../web-http/Web-HTTP-Reference-Headers-Accept-Encoding--1afaa705e2.md), [Accept-Language](../web-http/Web-HTTP-Reference-Headers-Accept-Language--12b7491af4.md), [TE](../web-http/Web-HTTP-Reference-Headers-TE--84610e6a74.md).
- [Header field definitions.](https://www.w3.org/Protocols/rfc2616/rfc2616-sec14.html)
