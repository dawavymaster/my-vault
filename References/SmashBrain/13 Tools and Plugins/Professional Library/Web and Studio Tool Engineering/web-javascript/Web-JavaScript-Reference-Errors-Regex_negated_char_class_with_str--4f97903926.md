---
title: 'MDN — SyntaxError: negated character class with strings in regular expression'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_negated_char_class_with_strings
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ca854dc528d7e2433c8da958e7922c909610078fb5db0ef6bc4dceb561f1368d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 171
---

# MDN — SyntaxError: negated character class with strings in regular expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Character class: ..., ^...](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) · [Unicode character class escape: \p{...}, \P{...}](Web-JavaScript-Reference-Regular_expressions-Unicode_character_cl--021bb9449d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_negated_char_class_with_strings) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_negated_char_class_with_strings/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_negated_char_class_with_strings/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "negated character class with strings in regular expression" occurs when a [`v`-mode character class](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) is negated and may be able to match a string (more than one character).

## Message

```plain
SyntaxError: Invalid regular expression: /[^\p{RGI_Emoji_Flag_Sequence}]/v: Negated character class may contain strings (V8-based)
SyntaxError: negated character class with strings in regular expression (Firefox)
SyntaxError: Invalid regular expression: negated class set may contain strings (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

In `v` mode, character classes are able to match more than 1 character. For example, `/[\q{abc}]/v` would match the sequence `"abc"`, and `/[\p{RGI_Emoji_Flag_Sequence}]/v` would match any character sequence that represents an emoji flag. However, negated character classes `[^...]` are not allowed to match strings, so `/[^\p{RGI_Emoji_Flag_Sequence}]/v` is invalid, because it's unclear how many characters it should match. For more information, see the [`v`-mode character class](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) reference.

## Examples

### Invalid cases

```js example-bad
/[^\p{RGI_Emoji_Flag_Sequence}]/v;
```

### Valid cases

```js example-good
// Matches two characters that are not an emoji flag sequence
/(?!\p{RGI_Emoji_Flag_Sequence})../v;
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Character class: `[...]`, `[^...]`](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md)
- [Unicode character class escape: `\p{...}`, `\P{...}`](Web-JavaScript-Reference-Regular_expressions-Unicode_character_cl--021bb9449d.md)
