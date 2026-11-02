---
title: MDN — Character reference
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Character_reference
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 62a1588dcf5b649b2dd5a506620aa8afeed9d495ff6a44776ccfb916ba847daa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 366
---

# MDN — Character reference

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML](Glossary-HTML--e5274ed210.md) · [Unicode](Glossary-Unicode--e4587a52bc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Character_reference) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/character_reference/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/character_reference/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

An [HTML](Glossary-HTML--e5274ed210.md) **character reference** is an [escape sequence](https://developer.mozilla.org/en-US/docs/Glossary/escape%20character) of [characters](https://developer.mozilla.org/en-US/docs/Glossary/character) that is used to represent another character in the rendered web page.

Character references are used as replacements for characters that are reserved in HTML, such as the less-than (`<`) and greater-than (`>`) symbols used by the HTML parser to identify element [tags](https://developer.mozilla.org/en-US/docs/Glossary/tag), or `"` or `'` within attributes, which may be enclosed by those characters.
They can also be used for invisible characters that would otherwise be impossible to type, including non-breaking spaces, control characters like left-to-right and right-to-left marks, and for characters that are hard to type on a standard keyboard.

There are three types of character references:

- **Named character references**
  - : These use a name string between an ampersand (`&`) and a semicolon (`;`) to refer to the corresponding character.
    For example, `&lt;` is used for the less-than (`<`) symbol, and `&copy;` for the copyright symbol (`©`).
    The string used for the reference is often a [camel-cased](https://developer.mozilla.org/en-US/docs/Glossary/Camel%20case) initialization or contraction of the character name.

- **Decimal numeric character references**
  - : These references start with `&#`, followed by one or more ASCII digits representing the base-ten integer that corresponds to the character's [Unicode](Glossary-Unicode--e4587a52bc.md) [code point](https://developer.mozilla.org/en-US/docs/Glossary/code%20point), and ending with `;`.
    For example, the decimal character reference for `<` is `&#60;`, because the Unicode code point for the symbol is `U+0003C`, and `3C` hexadecimal is 60 in decimal.

- **Hexadecimal numeric character references**
  - : These references start with `&#x` or `&#X`, followed by one or more ASCII hex digits, representing the hexadecimal integer that corresponds to the character's Unicode code point, and ending with `;`.
    For example, the hexadecimal character reference for `<` is `&#x3C;` or `&#X3C;`, because the Unicode code point for the symbol is `U+0003C`.

A very small subset of useful named character references along with their unicode code points are listed below.

| Character | Named reference | Unicode code-point |
| --------- | --------------- | ------------------ |
| &         | `&amp;`         | U+00026            |
| <         | `&lt;`          | U+0003C            |
| >         | `&gt;`          | U+0003E            |
| "         | `&quot;`        | U+00022            |
| '         | `&apos;`        | U+00027            |
|           | `&nbsp;`        | U+000A0            |
| –         | `&ndash;`       | U+02013            |
| —         | `&mdash;`       | U+02014            |
| ©         | `&copy;`        | U+000A9            |
| ®         | `&reg;`         | U+000AE            |
| ™         | `&trade;`       | U+02122            |
| ≈         | `&asymp;`       | U+02248            |
| ≠         | `&ne;`          | U+02260            |
| £         | `&pound;`       | U+000A3            |
| €         | `&euro;`        | U+020AC            |
| °         | `&deg;`         | U+000B0            |

The full list of HTML named character references [can be found in the HTML specification here](https://html.spec.whatwg.org/multipage/named-characters.html#named-character-references).

## See also

- Related glossary terms:
  - [Character](https://developer.mozilla.org/en-US/docs/Glossary/Character)
  - [Escape character](https://developer.mozilla.org/en-US/docs/Glossary/Escape%20character)
  - [Code point](https://developer.mozilla.org/en-US/docs/Glossary/Code%20point)
  - [Unicode](Glossary-Unicode--e4587a52bc.md)
