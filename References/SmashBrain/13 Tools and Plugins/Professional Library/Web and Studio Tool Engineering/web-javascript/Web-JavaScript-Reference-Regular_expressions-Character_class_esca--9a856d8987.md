---
title: 'MDN — Character class escape: \d, \D, \w, \W, \s, \S'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_class_escape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f3f7e979e2810a79c7ea80880e579616f0ecda505b73813c077e4997815100d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 403
---

# MDN — Character class escape: \d, \D, \w, \W, \s, \S

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [RegExp.prototype.ignoreCase](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_class_escape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/character_class_escape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/character_class_escape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.character_class_escape`

## Reference text

A **character class escape** is an escape sequence that represents a set of characters.

## Syntax

```regex
\d, \D
\s, \S
\w, \W
```

> [!NOTE]
> `,` is not part of the syntax.

## Description

Unlike [character escapes](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md), character class escapes represent a predefined _set_ of characters, much like a [character class](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md). The following character classes are supported:

- `\d`
  - : Matches any digit character. Equivalent to `[0-9]`.
- `\w`
  - : Matches any word character, where a word character includes letters (A–Z, a–z), numbers (0–9), and underscore (\_). If the regex is [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) and the [`i`](Web-JavaScript-Reference-Global_Objects-RegExp-ignoreCase--aefd98e481.md) flag is set, it also matches other Unicode characters that get canonicalized to one of the characters above through [case folding](https://unicode.org/Public/UCD/latest/ucd/CaseFolding.txt).
- `\s`
  - : Matches any [whitespace](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) or [line terminator](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) character.

The uppercase forms `\D`, `\W`, and `\S` create complement character classes for `\d`, `\w`, and `\s`, respectively. They match any character that is not in the set of characters matched by the lowercase form.

[Unicode character class escapes](Web-JavaScript-Reference-Regular_expressions-Unicode_character_cl--021bb9449d.md) start with `\p` and `\P`, but they are only supported in [Unicode-aware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md). In Unicode-unaware mode, they are [identity escapes](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md) for the `p` or `P` character.

Character class escapes can be used in [character classes](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md). However, they cannot be used as boundaries of character ranges, which is only allowed as a [deprecated syntax for web compatibility](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md), and you should not rely on it.

## Examples

### Splitting by whitespace

The following example splits a string into an array of words, supporting all kinds of whitespace separators:

```js
function splitWords(str) {
  return str.split(/\s+/);
}

splitWords(`Look at the stars
Look  how they\tshine for you`);
// ['Look', 'at', 'the', 'stars', 'Look', 'how', 'they', 'shine', 'for', 'you']
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_class_escape)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_class_escape)

## See also

- [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Character class: `[...]`, `[^...]`](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md)
- [Unicode character class escape: `\p{...}`, `\P{...}`](Web-JavaScript-Reference-Regular_expressions-Unicode_character_cl--021bb9449d.md)
- [Character escape: `\n`, `\u{...}`](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)
- [Disjunction: `|`](Web-JavaScript-Reference-Regular_expressions-Disjunction--898cd61228.md)
