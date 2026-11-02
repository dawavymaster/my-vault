---
title: MDN — `<ident>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ident
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: becbd5ef6a1f167fbe85aa127cc97c03901a386e4b88071a0bce778225a4e61f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 378
---

# MDN — `<ident>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Unicode](../glossary/Glossary-Unicode--e4587a52bc.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`<custom-ident>` CSS type](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) · [`<dashed-ident>` CSS type](Web-CSS-Reference-Values-dashed-ident--2392119925.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ident) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/ident/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/ident/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- spec-urls: `https://drafts.csswg.org/css-values/#typedef-ident`

## Reference text

The **`<ident>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) denotes an arbitrary unquoted string of characters used as an [identifier](https://developer.mozilla.org/en-US/docs/Glossary/identifier).

## Syntax

A CSS identifier consists of one or more characters, which can be any of the following:

- any [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) character in the ranges `A-Z` and `a-z`
- any decimal digit (`0` to `9`)
- a hyphen (`-`)
- an underscore (`_`)
- any other [Unicode](../glossary/Glossary-Unicode--e4587a52bc.md) character `U+00A0` and higher (that is, any other non-ASCII Unicode character)
- an [escaped character](#escaping_characters)

Additionally, an identifier must not start with an unescaped digit, and must not start with an unescaped hyphen followed by an unescaped digit.

Note that `id1`, `Id1`, `iD1` and `ID1` are all different identifiers because they are [case-sensitive](https://en.wikipedia.org/wiki/Case_sensitivity). On the other hand, since there are several ways to escape a character, `toto\?` and `toto\3F` are the same identifiers.

### Escaping characters

[Escaping a character](https://developer.mozilla.org/en-US/docs/Glossary/Escape%20character) means representing it in a way that changes how it is interpreted by a software system. In CSS, you can escape a character by adding a backslash (`\`) in front of the character. Any character, except the hexadecimal digits `0-9`, `a-f`, and `A-F`, can be escaped in this way. For example, `&` can be escaped as `\&`.

You can also escape any character with a backslash followed by the character's [Unicode](../glossary/Glossary-Unicode--e4587a52bc.md) [code point](https://developer.mozilla.org/en-US/docs/Glossary/code%20point) represented by one to six hexadecimal digits. For example, `&` can be escaped as `\26`. In this usage, if the escaped character is followed by a hexadecimal digit, do one of the following:

- Place a space or other whitespace character after the Unicode code point.
- Provide the full six-digit Unicode code point of the character being escaped.

For example, the string `&123` can be escaped as `\26 123` (with a whitespace) or `\000026123` (with the six-digit Unicode code point for `&`) to ensure that `123` is not considered as part of the escape pattern.

## Examples

### Valid identifiers

```plain example-good
nono79        /* A mix of alphanumeric characters and numbers */
ground-level  /* A mix of alphanumeric characters and a dash */
-test         /* A hyphen followed by alphanumeric characters */
--toto        /* A custom-property like identifier */
_internal     /* An underscore followed by alphanumeric characters */
\22 toto      /* An escaped character followed by alphanumeric characters */
\000022toto   /* Same as the previous example */
scooby\.doo   /* A correctly escaped period */
🔥123         /* A non-ASCII character followed by numbers */
```

### Invalid identifiers

```plain example-bad
34rem     /* Must not start with a decimal digit */
-12rad    /* Must not start with a dash followed by a decimal digit */
scooby.doo  /* ASCII characters apart from alphanumerics must be escaped */
'scoobyDoo' /* Treated as a string */
"scoobyDoo" /* Treated as a string */
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/ident)

## Browser compatibility

_As this type is not a real type but a convenience type used to simplify the definition of other CSS syntax, there is no browser compatibility information as such._

## See also

- [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
- [&lt;dashed-ident&gt;](Web-CSS-Reference-Values-dashed-ident--2392119925.md)
