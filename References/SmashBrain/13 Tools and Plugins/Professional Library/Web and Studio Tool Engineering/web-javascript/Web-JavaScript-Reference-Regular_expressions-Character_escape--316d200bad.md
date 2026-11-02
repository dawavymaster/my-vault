---
title: 'MDN — Character escape: \n, \u{...}'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_escape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 09112d4c5bb72d9fc4d871026beec7da95c353cc8bf5ff3059404fb6a69010c2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 778
---

# MDN — Character escape: \n, \u{...}

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Backreference: \1, \2](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_escape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/character_escape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/character_escape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.character_escape`

## Reference text

A **character escape** represents a character that may not be able to be conveniently represented in its literal form.

## Syntax

<!-- Note: the {} need to be double-escaped, once for Yari -->

```regex
\f, \n, \r, \t, \v
\cA, \cB, …, \cz
\0
\^, \$, \\, \., \*, \+, \?, \(, \), \[, \], \\{, \\}, \|, \/

\xHH
\uHHHH
\u{H…H}
```

> [!NOTE]
> `,` is not part of the syntax.

### Parameters

- `H…H`
  - : A hexadecimal number representing the Unicode code point of the character. The `\xHH` form must have two hexadecimal digits; the `\uHHHH` form must have four; the `\u{H…H}` form may have 1 to 6 hexadecimal digits.

## Description

The following character escapes are recognized in regular expressions:

- `\f`, `\n`, `\r`, `\t`, `\v`
  - : Same as those in [string literals](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), except `\b`, which represents a [word boundary](Web-JavaScript-Reference-Regular_expressions-Word_boundary_assert--e46f78e163.md) in regexes unless in a [character class](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md).
- `\c` followed by a letter from `A` to `Z` or `a` to `z`
  - : Represents the control character with value equal to the letter's character value modulo 32. For example, `\cJ` represents line break (`\n`), because the code point of `J` is 74, and 74 modulo 32 is 10, which is the code point of line break. Because an uppercase letter and its lowercase form differ by 32, `\cJ` and `\cj` are equivalent. You can represent control characters from 1 to 26 in this form.
- `\0`
  - : Represents the U+0000 NUL character. Cannot be followed by a digit (which makes it a [legacy octal escape](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) sequence).
- `\^`, `\$`, `\\`, `\.`, `\*`, `\+`, `\?`, `\(`, `\)`, `\[`, `\]`, `\\{`, `\\}`, `\|`, `\/`
  - : Represents the character itself. For example, `\\` represents a backslash, and `\(` represents a left parenthesis. These are [syntax characters](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md) in regexes (`/` is the delimiter of a regex literal), so they require escaping unless in a [character class](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md).
- `\xHH`
  - : Represents the character with the given hexadecimal Unicode code point. The hexadecimal number must be exactly two digits long.
- `\uHHHH`
  - : Represents the character with the given hexadecimal Unicode code point. The hexadecimal number must be exactly four digits long. Two such escape sequences can be used to represent a surrogate pair in [Unicode-aware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md). (In Unicode-unaware mode, they are always two separate characters.)
- `\u{H…H}`
  - : ([Unicode-aware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) only) Represents the character with the given hexadecimal Unicode code point. The hexadecimal number can be from 1 to 6 digits long.

In [Unicode-unaware mode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md), escape sequences that are not one of the above become _identity escapes_: they represent the character that follows the backslash. For example, `\a` represents the character `a`. This behavior limits the ability to introduce new escape sequences without causing backward compatibility issues, and is therefore forbidden in Unicode-aware mode.

In Unicode-unaware mode, `]`, `{`, and `}` may appear [literally](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md) if it's not possible to parse them as the end of a character class or quantifier delimiters. This is a [deprecated syntax for web compatibility](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md), and you should not rely on it.

In Unicode-unaware mode, escape sequences within [character classes](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md) of the form `\cX` where `X` is a number or `_` are decoded in the same way as those with [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) letters: `\c0` is the same as `\cP` when taken modulo 32. In addition, if the form `\cX` is encountered anywhere where `X` is not one of the recognized characters, then the backslash is treated as a literal character. These syntaxes are also deprecated.

```js
/[\c0]/.test("\x10"); // true
/[\c_]/.test("\x1f"); // true
/[\c*]/.test("\\"); // true
/\c/.test("\\c"); // true
/\c0/.test("\\c0"); // true (the \c0 syntax is only supported in character classes)
```

## Examples

### Using character escapes

Character escapes are useful when you want to match a character that is not easily represented in its literal form. For example, you cannot use a line break literally in a regex literal, so you must use a character escape:

```js
const pattern = /a\nb/;
const string = `a
b`;
console.log(pattern.test(string)); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_escape)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Character_escape)

## See also

- [Character classes](Web-JavaScript-Guide-Regular_expressions-Character_classes--6c27d6afec.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Character class: `[...]`, `[^...]`](Web-JavaScript-Reference-Regular_expressions-Character_class--6e1bf458a3.md)
- [Character class escape: `\d`, `\D`, `\w`, `\W`, `\s`, `\S`](Web-JavaScript-Reference-Regular_expressions-Character_class_esca--9a856d8987.md)
- [Literal character: `a`, `b`](Web-JavaScript-Reference-Regular_expressions-Literal_character--36bdc4306c.md)
- [Unicode character class escape: `\p{...}`, `\P{...}`](Web-JavaScript-Reference-Regular_expressions-Unicode_character_cl--021bb9449d.md)
- [Backreference: `\1`, `\2`](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md)
- [Named backreference: `\k<name>`](Web-JavaScript-Reference-Regular_expressions-Named_backreference--4d960a0a2f.md)
- [Word boundary assertion: `\b`, `\B`](Web-JavaScript-Reference-Regular_expressions-Word_boundary_assert--e46f78e163.md)
