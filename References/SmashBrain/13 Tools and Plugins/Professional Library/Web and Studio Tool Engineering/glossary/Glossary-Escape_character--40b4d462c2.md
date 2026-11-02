---
title: MDN — Escape character
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Escape_character
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e7564e834d1d846d2877dd7b9c0a8303071ef5a93957ae5f5b0c2680eab2965b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — Escape character

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<ident>` CSS type](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md) · [Lexical grammar](../web-javascript/Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Regular expressions](../web-javascript/Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character escape: \n, \u{...}](../web-javascript/Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Escape_character) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/escape_character/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/escape_character/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An **escape character** is a [character](https://developer.mozilla.org/en-US/docs/Glossary/character) that causes one or more characters that follow it to be interpreted differently. This forms an **escape sequence**, which is often used to represent a character that has an alternative meaning when printed literally, such as the quote character in a string literal. Escape sequences can have other usages too, especially in [regular expressions](../web-javascript/Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md).

- In JavaScript [regexes](../web-javascript/Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md), [string literals](../web-javascript/Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), and [identifiers](../web-javascript/Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), we can use the backslash (`\`) to escape characters like `\'`, `\"`, `\u0026`, etc.
- In CSS identifiers, we can use the backslash (`\`) to escape characters like `\\`, `\n`, `\26`, etc. See [escape characters](../web-css/Web-CSS-Reference-Values-ident--c6a2a30b4d.md) for more information.
- In HTML text content and attribute values, we can use [character references](https://developer.mozilla.org/en-US/docs/Glossary/character%20reference) like `&lt;`, `&#60;`, or `&#x3C;`.
- In [URLs](https://developer.mozilla.org/en-US/docs/Glossary/URL), we can use the percent sign (`%`) to escape characters like `%20`, `%3C`, `%3E`, etc.

## See also

- Related glossary terms:
  - [Character](https://developer.mozilla.org/en-US/docs/Glossary/Character)
  - [Character reference](https://developer.mozilla.org/en-US/docs/Glossary/Character%20reference)
  - [Code point](https://developer.mozilla.org/en-US/docs/Glossary/Code%20point)
- [Escape character](https://en.wikipedia.org/wiki/Escape_character) on Wikipedia
- [Escape sequence](https://en.wikipedia.org/wiki/Escape_sequence) on Wikipedia
