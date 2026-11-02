---
title: MDN — `@charset` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@charset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e4626d6a7c2a330795e9de9fc8ed5749c5664ea859456f35dcc3f0c6b9b01751
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 377
---

# MDN — `@charset` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Unicode](../glossary/Glossary-Unicode--e4587a52bc.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`content` CSS property](Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`<string>` CSS type](Web-CSS-Reference-Values-string--e0166458c2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@charset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@charset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@charset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.charset`

## Reference text

The **`@charset`** [CSS](Web-CSS--2f6ea8623d.md) rule specifies the character encoding used in the style sheet. This syntax is useful when using non-[ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters in some CSS properties, like [content](Web-CSS-Reference-Properties-content--d4510d39ad.md). Although the first character in `@charset` is the `@` symbol, it is not an [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md). It is a specific byte sequence that can only be placed at the very beginning of a stylesheet. No other characters, except the Unicode byte-order mark, are allowed before it. It also does not follow normal CSS syntax rules such as use of quotes or whitespace.

If a `@charset` is not recognized as the charset declaration, it is parsed as a normal at-rule. The [CSS syntax](Web-CSS-Guides-Syntax--364bd38e93.md) module deprecates this fallback behavior, defining it as an unrecognized legacy rule to be dropped when a stylesheet is grammar-checked.

As there are several ways to define the character encoding of a style sheet, the browser will try the following methods in the following order (and stop as soon as one yields a result):

1. The value of the [Unicode byte-order](https://en.wikipedia.org/wiki/Byte_order_mark) character placed at the beginning of the file.
2. The value given by the `charset` attribute of the `Content-Type:` HTTP header or the equivalent in the protocol used to serve the style sheet.
3. The `@charset` CSS declaration.
4. Use the character encoding defined by the referring document: the `charset` attribute of the [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element. This method is obsolete and should not be used.
5. Assume that the document is UTF-8.

## Syntax

```css
@charset "UTF-8";
@charset "iso-8859-15";
```

### Parameters

- _charset_
  - : A [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md) denoting the character encoding to be used. It must be the name of a web-safe character encoding defined in the [IANA-registry](https://www.iana.org/assignments/character-sets), and must be double-quoted, following exactly one space character (U+0020), and immediately terminated with a semicolon. If several names are associated with an encoding, only the one marked with _preferred_ must be used.

## Formal syntax

Note that the `@charset` rule is not parsed via syntax, but via a specific byte sequence of the following form:

```plain
@charset "<charset>";
```

## Examples

### Valid and invalid charset declarations

```css-nolint example-good
@charset "UTF-8"; /* Set the encoding of the style sheet to Unicode UTF-8 */
```

```css-nolint example-bad
@charset 'iso-8859-15'; /* Invalid, wrong quotes used */
@charset  "UTF-8"; /* Invalid, more than one space */
 @charset "UTF-8"; /* Invalid, there is a character (a space) before the declarations */
@charset UTF-8; /* Invalid, the charset is a CSS <string> and requires double-quotes */
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@charset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@charset)

## See also

- [Character set](https://developer.mozilla.org/en-US/docs/Glossary/Character_set) glossary entry
- [Unicode](../glossary/Glossary-Unicode--e4587a52bc.md) glossary entry
