---
title: 'MDN — SyntaxError: invalid decimal escape in regular expression'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_decimal_escape
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de864f426aafa44d0c81104fddc67f14b24dbdec2e63378b97c46ae66ee10108
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 196
---

# MDN — SyntaxError: invalid decimal escape in regular expression

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [SyntaxError: invalid identity escape in regular expression](Web-JavaScript-Reference-Errors-Regex_invalid_identity_escape--1613c33e3b.md) · [RegExp.prototype.unicode](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Backreference: \1, \2](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md) · [Character escape: \n, \u{...}](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Regex_invalid_decimal_escape) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_decimal_escape/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/regex_invalid_decimal_escape/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "invalid decimal escape in regular expression" occurs when a legacy [octal escape sequence](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) is used in a [Unicode-aware](Web-JavaScript-Reference-Global_Objects-RegExp-unicode--d1819fe4b5.md) regular expression pattern.

## Message

```plain
SyntaxError: Invalid regular expression: /\00/u: Invalid decimal escape (V8-based)
SyntaxError: invalid decimal escape in regular expression (Firefox)
SyntaxError: Invalid regular expression: invalid octal escape for Unicode pattern (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

In a regular expression, `\0` followed by another digit is a _legacy octal escape sequence_. The same syntax is banned in template strings and strict-mode string literals. In regexes, this feature is disabled by the Unicode-aware modes (`u` and `v`). `\0` _not_ followed by another digit is a valid escape sequence that represents the null character (U+0000).

`\` followed by a non-zero digit is a [backreference](Web-JavaScript-Reference-Regular_expressions-Backreference--db51ef2f1e.md), and is invalid in Unicode-aware mode if it doesn't refer to a capturing group; see [invalid identity escape](Web-JavaScript-Reference-Errors-Regex_invalid_identity_escape--1613c33e3b.md) for more information.

## Examples

### Invalid cases

```js example-bad
/\00/u;
/\01/u;
```

### Valid cases

```js example-good
// If you want to match NULL followed by a digit, use a character class
/[\0]0/u;
// If you want to match a character by its character value, use \x
/\x01/u;
```

## See also

- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Escape sequences](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Character escape: `\n`, `\u{...}`](Web-JavaScript-Reference-Regular_expressions-Character_escape--316d200bad.md)
